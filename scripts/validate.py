#!/usr/bin/env python3
"""Validate data/ai-crawlers.json before it ships.

Run locally:  python3 scripts/validate.py
CI runs the same script on every push and pull request.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "ai-crawlers.json"

REQUIRED = (
    "name",
    "operator",
    "category",
    "robots_token",
    "ua_match",
    "verify",
    "respects_robots",
)
ALLOWED_CATEGORIES = {"training", "search", "user", "directive-only", "mixed"}


def main() -> int:
    try:
        doc = json.loads(DATA.read_text(encoding="utf-8"))
    except FileNotFoundError:
        print(f"FAIL: {DATA} not found")
        return 1
    except json.JSONDecodeError as exc:
        print(f"FAIL: invalid JSON: {exc}")
        return 1

    crawlers = doc.get("crawlers")
    if not isinstance(crawlers, list) or not crawlers:
        print("FAIL: 'crawlers' must be a non-empty array")
        return 1

    errors = []
    seen = set()

    for i, crawler in enumerate(crawlers):
        label = crawler.get("name") or f"crawlers[{i}]"

        for key in REQUIRED:
            if key not in crawler:
                errors.append(f"{label}: missing required field '{key}'")

        category = crawler.get("category")
        if category not in ALLOWED_CATEGORIES:
            errors.append(f"{label}: invalid category {category!r}")

        name = crawler.get("name")
        if name:
            if name in seen:
                errors.append(f"{label}: duplicate name")
            seen.add(name)

        if not str(crawler.get("robots_token") or "").strip():
            errors.append(f"{label}: empty robots_token")

        ua_match = crawler.get("ua_match")
        if category == "directive-only":
            # These have no user agent by definition; ua_match is null on purpose.
            if ua_match not in (None, ""):
                errors.append(f"{label}: directive-only crawler should have ua_match null")
        elif not str(ua_match or "").strip():
            errors.append(f"{label}: empty ua_match")
        if not isinstance(crawler.get("verify"), dict) or not crawler["verify"]:
            errors.append(f"{label}: 'verify' must be a non-empty object")

    if errors:
        print(f"FAIL: {len(errors)} problem(s)")
        for error in errors:
            print("  -", error)
        return 1

    categories = sorted({c["category"] for c in crawlers})
    print(f"OK: {len(crawlers)} crawlers, {len(seen)} unique names, categories={categories}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
