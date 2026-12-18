"""Clean a local Telco Customer Churn CSV and print observed churn by contract."""
import argparse
import csv
from collections import Counter
from decimal import Decimal, InvalidOperation
from pathlib import Path
from statistics import median


def clean(rows):
    """Retain labels and identifiers, filling missing total charges with the median."""
    seen = set()
    totals = []
    for line, row in enumerate(rows, start=2):
        if None in row or None in row.values():
            raise ValueError(f"Row {line} has an unexpected column count")
        row.update({key: value.strip() for key, value in row.items()})
        if not row["customerID"] or row["customerID"] in seen:
            raise ValueError(f"Row {line} has a blank or repeated customerID")
        seen.add(row["customerID"])
        if row["Churn"] not in {"Yes", "No"} or not row["Contract"]:
            raise ValueError(f"Check Churn and Contract on row {line}")
        if row["TotalCharges"]:
            try:
                amount = Decimal(row["TotalCharges"])
            except InvalidOperation as exc:
                raise ValueError(f"Invalid TotalCharges on row {line}") from exc
            if not amount.is_finite() or amount < 0:
                raise ValueError(f"Invalid TotalCharges on row {line}")
            totals.append(amount)
    if not totals:
        raise ValueError("At least one valid TotalCharges value is required")
    replacement = str(median(totals))
    for row in rows:
        if not row["TotalCharges"]:
            row["TotalCharges"] = replacement
    return len(rows) - len(totals)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("--output", type=Path, default=Path("cleaned_churn_data.csv"))
    args = parser.parse_args()
    if args.source.resolve() == args.output.resolve():
        parser.error("Choose a different output path to preserve the original data")
    try:
        with args.source.open(encoding="utf-8-sig", newline="") as stream:
            reader = csv.DictReader(stream)
            fields = reader.fieldnames or []
            required = {"customerID", "Churn", "TotalCharges", "Contract"}
            if not required.issubset(fields) or len(set(fields)) != len(fields):
                parser.error("Check for missing or duplicate CSV headers")
            rows = list(reader)
        imputed = clean(rows)
        with args.output.open("w", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=fields)
            writer.writeheader()
            writer.writerows(rows)
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))
    counts = Counter(r["Contract"] for r in rows)
    churn = Counter(r["Contract"] for r in rows if r["Churn"] == "Yes")
    print(f"Wrote {len(rows)} customers to {args.output}. Filled {imputed} missing totals.")
    for contract in sorted(counts):
        print(f"{contract}  {churn[contract]}/{counts[contract]}  {churn[contract]/counts[contract]:.1%}")


if __name__ == "__main__":
    main()
