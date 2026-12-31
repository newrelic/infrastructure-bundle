#!/usr/bin/env python3
"""Run: python3 .github/scripts/test_repo_advisories.py"""
from repo_advisories import is_patched

PATCHED = "2.0.9, 2.2.4, 2.3.1"  # one fix per release line, as GitHub lists them
assert is_patched("v2.3.9", PATCHED)
assert is_patched("v2.0.10", PATCHED)
assert is_patched("v2.4.0", PATCHED)  # past the highest fix
assert not is_patched("v2.0.8", PATCHED)
assert not is_patched("v2.3.0", PATCHED)
assert not is_patched("v2.1.5", PATCHED)  # no fix on its line, older than the highest
assert not is_patched("v0.0.6", "v0.1.0")
assert not is_patched("v1.0.0", None)
print("ok")
