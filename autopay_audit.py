"""Review recurring-payment transactions from a fictional ledger (INR)."""
from __future__ import annotations
import argparse
import csv
from collections import defaultdict
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path

D = Decimal
REQUIRED = {"transaction_id", "date", "mandate_id", "merchant", "kind", "amount", "review_status"}
STATES = {"wanted", "unwanted", "uncertain"}


def load_ledger(path):
    rows = []
    ids = set()
    mandates = {}
    with open(path, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        if not REQUIRED.issubset(reader.fieldnames or []):
            raise ValueError("Missing required columns")
        for line, r in enumerate(reader, 2):
            try:
                row = {key: r[key].strip() for key in REQUIRED}
                row["date"] = date.fromisoformat(row["date"])
                row["amount"] = D(row["amount"])
                if not row["amount"].is_finite() or row["amount"] <= 0 or row["amount"].as_tuple().exponent < -2:
                    raise ValueError("Amount must be positive with at most two decimal places")
                if not all(row[k] for k in ("transaction_id", "mandate_id", "merchant")):
                    raise ValueError("Identifiers and merchant must be non-empty")
                if row["kind"] not in {"debit", "refund"} or row["review_status"] not in STATES:
                    raise ValueError("Unknown transaction kind or review status")
                if row["transaction_id"] in ids:
                    raise ValueError("Duplicate transaction ID")
                ids.add(row["transaction_id"])
                signature = (row["merchant"], row["review_status"])
                previous = mandates.setdefault(row["mandate_id"], signature)
                if previous != signature:
                    raise ValueError("Inconsistent merchant or review status for mandate")
            except (ValueError, InvalidOperation, AttributeError, TypeError) as exc:
                raise ValueError(f"Invalid row {line}: {exc}") from exc
            rows.append(row)
    if not rows:
        raise ValueError("No transactions")
    return rows


def summarize(rows):
    summary = {}
    months = defaultdict(lambda: {"debit": D(0), "refund": D(0)})
    for row in rows:
        mid = row["mandate_id"]
        current = summary.setdefault(mid, {
            "merchant": row["merchant"], "status": row["review_status"], "debit": D(0), "refund": D(0), "count": 0
        })
        current[row["kind"]] += row["amount"]
        current["count"] += 1
        months[row["date"].strftime("%Y-%m")][row["kind"]] += row["amount"]
    for item in summary.values():
        item["net"] = item["debit"] - item["refund"]
    totals = {key: sum((item[key] for item in summary.values()), D(0)) for key in ("debit", "refund", "net")}
    by_status = {state: sum((item["net"] for item in summary.values() if item["status"] == state), D(0))
                 for state in sorted(STATES)}
    return summary, months, totals, by_status


def money(amount):
    return f"INR {amount:,.2f}"


def report(rows):
    mandates, months, totals, status = summarize(rows)
    lines = ["# Recurring-payment review", "",
             "**Synthetic example:** fictional merchants and transactions. No bank statements or personal data included.", "",
             f"- Records: {len(rows)}; unique mandates: {len(mandates)}",
             f"- Gross debits: {money(totals['debit'])}; refunds: {money(totals['refund'])}",
             f"- Net recurring expenditure: {money(totals['net'])}", "",
             "| User review state | Net amount | Meaning |", "| --- | ---: | --- |",
             f"| Wanted | {money(status['wanted'])} | User wants the service |",
             f"| Unwanted | {money(status['unwanted'])} | User marked service unwanted |",
             f"| Uncertain | {money(status['uncertain'])} | Needs manual review; not confirmed leakage |", "",
             "## Mandate-level review", "", "| Mandate | Merchant | Status | Debits | Refunds | Net |", "| --- | --- | --- | ---: | ---: | ---: |"]
    for mid, item in sorted(mandates.items(), key=lambda pair: (-pair[1]["net"], pair[0])):
        lines.append(f"| {mid} | {item['merchant']} | {item['status']} | {money(item['debit'])} | {money(item['refund'])} | {money(item['net'])} |")
    lines.extend(["", "## Monthly ledger totals", "", "| Month | Debits | Refunds | Net |", "| --- | ---: | ---: | ---: |"])
    for month, m in sorted(months.items()):
        lines.append(f"| {month} | {money(m['debit'])} | {money(m['refund'])} | {money(m['debit'] - m['refund'])} |")
    lines.extend(["", "## Review workflow", "",
                  "- Confirm whether each flagged service is currently wanted; automatic payment alone is not leakage.",
                  "- Check transaction history and refunds before interpreting spend.",
                  "- Review cancellation or mandate settings with the relevant provider if a service is unwanted.", "",
                  "Amounts reflect the selected ledger only. A refund may relate to an earlier period; negative net values are possible. This tool never cancels mandates, links to accounts or makes payments.", ""])
    return "\n".join(lines)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("input", type=Path)
    p.add_argument("--output", type=Path)
    args = p.parse_args()
    output = report(load_ledger(args.input))
    if args.output:
        args.output.write_text(output, encoding="utf-8")
    else:
        print(output)


if __name__ == "__main__":
    main()
