#!/usr/bin/env python3
"""Usage: go_stdlib_cves.py <out.txt> --sbom <syft.json>...

NVD and the Go advisory database describe new Go CVEs weeks after Go publishes them, but the Go CNA's own CVE records
already carry the affected and fixed Go versions. List the CVEs the Go CNA published recently (NVD, for the CVSS
severity), read each record from cve.org, and report every binary built with an affected Go version as
"target | stdlib | CVE | severity | fix" rows."""
import argparse, json, re, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone

WINDOW_DAYS = 90  # how far back to look; databases catch up within weeks, and NVD accepts at most 120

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
    return tuple(int(x or 0) for x in m.groups())

def severity(cve):
    for key in ("cvssMetricV40", "cvssMetricV31", "cvssMetricV30", "cvssMetricV2"):
        for metric in cve.get("metrics", {}).get(key, []):
            return (metric["cvssData"].get("baseSeverity") or metric.get("baseSeverity") or "UNKNOWN").upper()
    return "UNKNOWN"

def recent_go_cves():
    """{CVE id: severity} for the CVEs the Go CNA published in the last WINDOW_DAYS."""
    end = datetime.now(timezone.utc)
    fmt = "%Y-%m-%dT%H:%M:%S.000"
    url = ("https://services.nvd.nist.gov/rest/json/cves/2.0?sourceIdentifier=security@golang.org&resultsPerPage=2000"
           f"&pubStartDate={(end - timedelta(days=WINDOW_DAYS)).strftime(fmt)}&pubEndDate={end.strftime(fmt)}")
    return {v["cve"]["id"]: severity(v["cve"]) for v in fetch(url)["vulnerabilities"]}

def affected_go_versions(cve_id):
    """(first affected, fixed in) Go version ranges of a CVE; modules such as golang.org/x/net are not Go releases."""
    ranges = []
    for entry in fetch(f"https://cveawg.mitre.org/api/cve/{cve_id}")["containers"]["cna"].get("affected", []):
        name = entry.get("packageName") or entry.get("product") or ""
        if "." in name.split("/")[0]:
            continue
        for v in entry.get("versions", []):
            if v.get("status") == "affected" and v.get("lessThan"):
                ranges.append((version(v["version"]), version(v["lessThan"]), v["lessThan"]))
    return ranges

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--sbom", nargs="+", required=True)
    a = ap.parse_args()
    cves = recent_go_cves()
    with ThreadPoolExecutor(8) as ex:
        ranges = dict(zip(cves, ex.map(affected_go_versions, cves)))
    rows = set()
    for path in a.sbom:
        with open(path) as f:
            for art in json.load(f)["artifacts"]:
                m = art["type"] == "go-module" and art["name"] == "stdlib" and re.fullmatch(r"go(\d+\.\d+\.\d+)", art["version"])
                if not m:
                    continue
                go = version(m[1])
                for cve, sev in cves.items():
                    fix = next((fix for first, fixed, fix in ranges[cve] if first <= go < fixed), None)
                    if fix:
                        rows.add(f"{art['locations'][0]['path']} | stdlib | {cve} | {sev} | {fix}")
    with open(a.out, "w") as f:
        f.writelines(row + "\n" for row in sorted(rows))
    print(f"{len(cves)} Go CVEs from the last {WINDOW_DAYS} days, {len(rows)} binary/CVE findings")

if __name__ == "__main__":
    main()
