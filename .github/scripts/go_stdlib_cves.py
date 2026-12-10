#!/usr/bin/env python3
"""Usage: go_stdlib_cves.py <out.txt> --sbom <syft.json>...

NVD and the Go advisory database describe new Go CVEs weeks after Go publishes them, but the Go CNA's own CVE records
already carry the affected and fixed Go versions. List the CVEs the Go CNA published recently from NVD (which also gives
the CVSS severity), read each record from the cve.org API, and report every binary built with an affected Go version as
"target | stdlib | CVE | severity | fix" rows. Both APIs are public and need no key. A CVE whose record cannot be read
is skipped with a ::warning::; the other rows are still written."""
import argparse, json, re, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone

WINDOW_DAYS = 90  # how far back to look; databases catch up within weeks, and NVD rejects date ranges over 120 days

def fetch(url):
    for attempt in range(3):
        try:
            with urllib.request.urlopen(url, timeout=30) as r:
                return json.load(r)
        except OSError:
            if attempt == 2:
                raise
            time.sleep(5 * (attempt + 1))

def version(v):
    m = re.match(r"(\d+)(?:\.(\d+))?(?:\.(\d+))?", v)
    if not m:
        raise ValueError(f"not a version: {v!r}")
    return tuple(int(x or 0) for x in m.groups())

def severity(cve):
    for key in ("cvssMetricV40", "cvssMetricV31", "cvssMetricV30", "cvssMetricV2"):
        for metric in cve.get("metrics", {}).get(key, []):
            # CVSS v2 keeps baseSeverity outside cvssData
            return (metric["cvssData"].get("baseSeverity") or metric.get("baseSeverity") or "UNKNOWN").upper()
    return "UNKNOWN"

def recent_go_cves():
    """{CVE id: severity} for the CVEs the Go CNA published in the last WINDOW_DAYS."""
    end = datetime.now(timezone.utc)
    start = end - timedelta(days=WINDOW_DAYS)
    fmt = "%Y-%m-%dT%H:%M:%S.000"
    url = ("https://services.nvd.nist.gov/rest/json/cves/2.0?sourceIdentifier=security@golang.org&resultsPerPage=2000"
           f"&pubStartDate={start.strftime(fmt)}&pubEndDate={end.strftime(fmt)}")
    return {v["cve"]["id"]: severity(v["cve"]) for v in fetch(url)["vulnerabilities"]}

def affected_go_versions(cve_id):
    """[(first affected, fixed in, fixed-in text)] Go release ranges of a CVE, or None if its record cannot be read.
    Entries for modules such as golang.org/x/net (a dot in the first path segment) are not Go releases."""
    try:
        ranges = []
        for entry in fetch(f"https://cveawg.mitre.org/api/cve/{cve_id}")["containers"]["cna"].get("affected", []):
            name = entry.get("packageName") or entry.get("product") or ""
            if "." in name.split("/")[0]:
                continue
            for v in entry.get("versions", []):
                if v.get("status") == "affected" and v.get("lessThan"):
                    ranges.append((version(v["version"]), version(v["lessThan"]), v["lessThan"]))
        return ranges
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as e:
        print(f"::warning::{cve_id}: {type(e).__name__}: {e}", file=sys.stderr)
        return None

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--sbom", nargs="+", required=True)
    a = ap.parse_args()
    cves = recent_go_cves()
    if not cves:
        print("::warning::NVD returned no Go CVEs", file=sys.stderr)
    with ThreadPoolExecutor(8) as ex:
        ranges = dict(zip(cves, ex.map(affected_go_versions, cves)))
    failed = sum(r is None for r in ranges.values())
    rows, checked, skipped = set(), 0, 0
    for path in a.sbom:
        with open(path) as f:
            for art in json.load(f)["artifacts"]:
                if art["type"] != "go-module" or art["name"] != "stdlib":
                    continue
                m = re.match(r"go(\d+\.\d+\.\d+)", art["version"])  # also go1.25.1 X:boringcrypto, not go1.25rc1
                if not m or not art.get("locations"):
                    skipped += 1
                    continue
                checked += 1
                go = version(m[1])
                for cve, sev in cves.items():
                    fix = next((text for lo, hi, text in (ranges[cve] or []) if lo <= go < hi), None)
                    if fix:
                        rows.add(f"{art['locations'][0]['path']} | stdlib | {cve} | {sev} | {fix}")
    with open(a.out, "w") as f:
        f.writelines(row + "\n" for row in sorted(rows))
    print(f"{len(cves)} Go CVEs from the last {WINDOW_DAYS} days ({failed} unreadable), "
          f"{checked} stdlib binaries checked ({skipped} skipped), {len(rows)} binary/CVE findings")
    if not checked:
        print("::warning::no stdlib binary was checked", file=sys.stderr)
    if cves and failed == len(cves):
        sys.exit("every CVE record was unreadable")

if __name__ == "__main__":
    main()
