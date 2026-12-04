#!/usr/bin/env python3
"""Verify the persona kit: every registry entry resolves to a real, valid file.

Usage:
    python scripts/verify.py

Exit code 0 = all checks pass, 1 = errors found.
"""

import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REG = os.path.join(ROOT, "prompts", "registry.json")


def main():
    errors = []
    warnings = []

    try:
        with open(REG, "rb") as fh:
            reg = json.loads(fh.read().decode("utf-8-sig"))
    except (OSError, ValueError) as exc:
        print("[FAIL] cannot read registry: %s" % exc)
        return 1

    models = reg.get("models", [])
    if not models:
        errors.append("registry has no models")

    aliases = {}
    for m in models:
        name = m.get("name", "<unnamed>")
        if not m.get("policy"):
            errors.append("%s: missing 'policy'" % name)
        for key in ("policy", "adapter"):
            rel = m.get(key)
            if not rel:
                continue
            path = os.path.join(ROOT, rel)
            if not os.path.isfile(path):
                errors.append("%s: %s not found -> %s" % (name, key, rel))
                continue
            try:
                with open(path, "rb") as fh:
                    fh.read().decode("utf-8")
            except UnicodeDecodeError:
                errors.append("%s: %s is not valid UTF-8 -> %s" % (name, key, rel))
        for alias in m.get("aliases", []):
            key = alias.lower()
            if key in aliases:
                errors.append("duplicate alias '%s': %s vs %s" % (alias, aliases[key], name))
            else:
                aliases[key] = name

    fallback = reg.get("fallback", {})
    fb_rel = fallback.get("policy")
    if not fb_rel or not os.path.isfile(os.path.join(ROOT, fb_rel)):
        errors.append("fallback policy missing -> %s" % fb_rel)

    # A short match pattern placed before a longer one shadows it forever:
    # e.g. "kimi" before "kimi-k2" makes every kimi-k2 model resolve to K3.
    patterns = [(m.get("name", "?"), p.lower()) for m in models for p in m.get("match", [])]
    for i, (first_name, first_pat) in enumerate(patterns):
        for later_name, later_pat in patterns[i + 1:]:
            if first_name != later_name and first_pat != later_pat and first_pat in later_pat:
                warnings.append(
                    "match shadow: '%s' (%s) is a substring of '%s' (%s) and comes first"
                    % (first_pat, first_name, later_pat, later_name)
                )

    print("registry : %d models + fallback '%s'" % (len(models), fallback.get("name", "?")))
    print("aliases  : %d unique" % len(aliases))
    for w in warnings:
        print("[WARN] %s" % w)
    for e in errors:
        print("[FAIL] %s" % e)
    if errors:
        print("result   : FAIL (%d errors, %d warnings)" % (len(errors), len(warnings)))
        return 1
    print("result   : PASS (0 errors, %d warnings)" % len(warnings))
    return 0


if __name__ == "__main__":
    sys.exit(main())
