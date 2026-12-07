#!/usr/bin/env python3
"""Usage: go_toolchain.py <out.txt> --sbom <syft.json>...

Flags Go binaries built with a Go release older than a later patch release of the same minor version whose release notes
say it includes security fixes. Go lists those fixes in its release notes before NVD and the Go advisory database do.
Rows are "target | go-toolchain | GO-TOOLCHAIN-<fix> | HIGH | <fix>"; the severity is a policy, the notes do not rate the fixes."""
import argparse, html, json, re, urllib.request

SEVERITY = "HIGH"

def security_releases():
    page = urllib.request.urlopen("https://go.dev/doc/devel/release", timeout=30).read().decode("utf-8", "replace")
    text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", page)))
    found = re.findall(r"go(\d+)\.(\d+)\.(\d+) \(released [\d-]+\) includes (?:a )?security fix", text)
    return [tuple(map(int, v)) for v in found]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--sbom", nargs="+", required=True)
    a = ap.parse_args()
    releases = security_releases()
    rows = set()
    for path in a.sbom:
        with open(path) as f:
            for art in json.load(f)["artifacts"]:
                m = art["type"] == "go-module" and art["name"] == "stdlib" and re.fullmatch(r"go(\d+)\.(\d+)\.(\d+)", art["version"])
                if not m:
                    continue
                major, minor, patch = map(int, m.groups())
                newer = [r for r in releases if r[:2] == (major, minor) and r[2] > patch]
                if newer:
                    fix = "%d.%d.%d" % max(newer)
                    rows.add(f"{art['locations'][0]['path']} | go-toolchain | GO-TOOLCHAIN-{fix} | {SEVERITY} | {fix}")
    with open(a.out, "w") as f:
        f.writelines(row + "\n" for row in sorted(rows))
    print(f"{len(releases)} Go security releases read, {len(rows)} binaries behind one")

if __name__ == "__main__":
    main()
