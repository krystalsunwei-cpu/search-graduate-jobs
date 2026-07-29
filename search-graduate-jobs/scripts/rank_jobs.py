#!/usr/bin/env python3
"""Deduplicate and rank normalized graduate-job CSV records."""

import argparse
import csv
import sys
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit


WEIGHTS = {
    "role_alignment": 0.30,
    "qualification_match": 0.25,
    "constraint_compatibility": 0.20,
    "location_fit": 0.10,
    "freshness": 0.10,
    "preference_fit": 0.05,
}
TRACKING_KEYS = {"fbclid", "gclid", "source", "src", "ref", "referrer"}


def canonicalize(url: str) -> str:
    if not url.strip():
        return ""
    parts = urlsplit(url.strip())
    query = [(k, v) for k, v in parse_qsl(parts.query, keep_blank_values=True)
             if not k.lower().startswith("utm_") and k.lower() not in TRACKING_KEYS]
    return urlunsplit((parts.scheme.lower(), parts.netloc.lower(), parts.path.rstrip("/"), urlencode(query), ""))


def normalized(value: str) -> str:
    return " ".join(value.casefold().split())


def score(row: dict[str, str]) -> float | None:
    values = []
    for field, weight in WEIGHTS.items():
        raw = row.get(field, "").strip()
        if raw == "":
            return None
        value = float(raw)
        if not 0 <= value <= 5:
            raise ValueError(f"{field} must be between 0 and 5")
        values.append(value * weight)
    return round(20 * sum(values), 1)


def dedupe_key(row: dict[str, str]) -> tuple[str, ...]:
    url = canonicalize(row.get("canonical_url", ""))
    if url:
        return ("url", url)
    employer = normalized(row.get("employer", ""))
    req = normalized(row.get("requisition_id", ""))
    if employer and req:
        return ("req", employer, req)
    return ("fallback", employer, normalized(row.get("title", "")), normalized(row.get("location", "")))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Input CSV using the job-record schema")
    parser.add_argument("output", type=Path, help="Output ranked CSV")
    args = parser.parse_args()

    with args.input.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        missing = [field for field in WEIGHTS if field not in (reader.fieldnames or [])]
        if missing:
            parser.error("missing score columns: " + ", ".join(missing))
        rows = list(reader)
        fieldnames = list(reader.fieldnames or [])

    unique: dict[tuple[str, ...], dict[str, str]] = {}
    for line_number, row in enumerate(rows, start=2):
        row["canonical_url"] = canonicalize(row.get("canonical_url", ""))
        try:
            computed = score(row)
        except ValueError as exc:
            parser.error(f"line {line_number}: {exc}")
        row["weighted_score"] = "" if computed is None else f"{computed:.1f}"
        key = dedupe_key(row)
        previous = unique.get(key)
        if previous is None or float(row["weighted_score"] or -1) > float(previous["weighted_score"] or -1):
            unique[key] = row

    ranked = sorted(unique.values(), key=lambda row: float(row["weighted_score"] or -1), reverse=True)
    for index, row in enumerate(ranked, start=1):
        row["rank"] = str(index) if row["weighted_score"] else ""

    output_fields = ["rank", "weighted_score"] + [f for f in fieldnames if f not in {"rank", "weighted_score"}]
    with args.output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=output_fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(ranked)
    print(f"Wrote {len(ranked)} unique jobs to {args.output}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
