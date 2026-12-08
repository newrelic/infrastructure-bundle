#!/usr/bin/env bash
# Usage: grype-scan.sh <syft-sbom.json> <report.txt> <image-label>
# Scans a syft SBOM with Grype. Writes the fixable findings as "target | package | id | severity | fix" rows. The target
# is the binary or jar that carries the package, or "<image-label> (OS)" for apk/deb/rpm packages, which belong to no
# integration. The raw Grype JSON is kept next to <report.txt> as <name>.json for repo_advisories.py.
# GRYPE_CMD overrides the grype binary.
set -euo pipefail
sbom=$1 report=$2 label=$3
raw="${report%.txt}.json"

# Grype matches Java advisories on Maven coordinates. Syft only guesses CPEs such as apache:httpclient5,
# so add the coordinates from each jar's pom.properties.
jq '(.artifacts[] | select(.type == "java-archive" and .metadata.pomProperties.groupId != null)) |=
    (.metadata.pomProperties as $p | .cpes += [{source: "maven-coordinates",
      cpe: "cpe:2.3:a:\($p.groupId):\($p.artifactId):\(.version):*:*:*:*:maven:*:*"}])' \
  "$sbom" > "$sbom.maven"

# --by-cve reports the CVE id when an advisory has one, so the same issue has the id Trivy uses and merges with it.
# The Go advisory DB lags behind new Go security releases while NVD already lists them, so match the standard library
# by CPE too (it only flags binaries built with an affected Go version).
GRYPE_MATCH_JAVA_USING_CPES=true GRYPE_MATCH_GOLANG_ALWAYS_USE_CPE_FOR_STDLIB=true \
  "${GRYPE_CMD:-grype}" "sbom:$sbom.maven" -o json -q --by-cve > "$raw"

jq -r --arg label "$label" '.matches[] | select(.vulnerability.fix.state == "fixed")
  | "\(if .artifact.type | IN("apk", "deb", "rpm") then "\($label) (OS)" else .artifact.locations[0].path end) | \(.artifact.name) | \(.vulnerability.id) | \(.vulnerability.severity | ascii_upcase) | \(.vulnerability.fix.versions[0] // "n/a")"' "$raw" > "$report"
