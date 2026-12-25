"""Validate the SWYNEX simulated sensor interface and write a normalized CSV copy."""
from __future__ import annotations
import csv
import json
import math
from datetime import datetime
from pathlib import Path

REQUIRED_FIELDS = ["sample_id", "timestamp", "sensor", "value", "threshold", "status"]
ALLOWED_SENSORS = {"voltage", "current", "temperature"}
ALLOWED_STATUSES = {"open", "pending", "closed"}

def is_finite_number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)

def validate_record(record, row_number):
    errors = []
    if not isinstance(record, dict):
        return [f"row {row_number}: record must be an object"]
    for field in REQUIRED_FIELDS:
        if field not in record or record[field] is None or record[field] == "":
            errors.append(f"row {row_number}: missing or empty required field '{field}'")
    if errors:
        return errors

    if not isinstance(record["sample_id"], str) or not record["sample_id"].strip():
        errors.append(f"row {row_number}: sample_id must be a non-empty string")

    if not isinstance(record["timestamp"], str):
        errors.append(f"row {row_number}: timestamp must be an ISO-8601 string")
    else:
        try:
            parsed = datetime.fromisoformat(record["timestamp"].replace("Z", "+00:00"))
            if parsed.tzinfo is None or parsed.utcoffset() is None:
                errors.append(f"row {row_number}: timestamp must include a timezone")
        except ValueError:
            errors.append(f"row {row_number}: timestamp is not valid ISO-8601")

    if record["sensor"] not in ALLOWED_SENSORS:
        errors.append(f"row {row_number}: unsupported sensor '{record['sensor']}'")

    for field in ("value", "threshold"):
        try:
            number = float(record[field])
            if not math.isfinite(number):
                raise ValueError
        except (TypeError, ValueError):
            errors.append(f"row {row_number}: {field} must be a finite number")

    if record["status"] not in ALLOWED_STATUSES:
        errors.append(f"row {row_number}: unsupported status '{record['status']}'")
    return errors

def load_csv(path):
    with Path(path).open("r", newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames is None:
            raise ValueError("CSV is empty or has no header")
        missing = [field for field in REQUIRED_FIELDS if field not in reader.fieldnames]
        if missing:
            raise ValueError("CSV missing required columns: " + ", ".join(missing))
        records = []
        for row in reader:
            item = dict(row)
            for field in ("value", "threshold"):
                try:
                    item[field] = float(item[field])
                    if item[field].is_integer():
                        item[field] = int(item[field])
                except (TypeError, ValueError, AttributeError):
                    pass
            records.append(item)
        return records

def validate_records(records):
    if not records:
        return ["input contains no records"]
    errors = []
    for index, record in enumerate(records, start=1):
        errors.extend(validate_record(record, index))
    return errors

def write_csv(records, output_path):
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=REQUIRED_FIELDS)
        writer.writeheader()
        writer.writerows([{k: r[k] for k in REQUIRED_FIELDS} for r in records])

def main():
    import argparse
    parser = argparse.ArgumentParser(description="Validate simulated sensor CSV input.")
    parser.add_argument("input_csv")
    parser.add_argument("output_csv")
    args = parser.parse_args()
    try:
        records = load_csv(args.input_csv)
    except Exception as exc:
        print(f"FAIL: unable to read input: {exc}")
        raise SystemExit(1)
    errors = validate_records(records)
    if errors:
        print("FAIL: input validation")
        for error in errors:
            print(f"- {error}")
        raise SystemExit(1)
    write_csv(records, args.output_csv)
    print(f"PASS: {len(records)} records validated.")
    print(f"Output written: {args.output_csv}")

if __name__ == "__main__":
    main()
