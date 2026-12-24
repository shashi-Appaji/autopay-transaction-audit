# AutoPay Transaction Audit

An educational, privacy-conscious ledger review tool inspired by the MBA group research project **The Invisible Drain: AutoPay Awareness and Financial Leakage**.

**Status:** independently runnable practice project prepared with AI assistance. This is a new implementation, not the original research dataset or analysis. All bundled data is synthetic.

## Business problem

Recurring payments can be easy to overlook. The tool groups a ledger by user-confirmed mandate, distinguishes wanted, unwanted and uncertain charges, accounts for refunds, and produces a review report. It does not assume all recurring payments are wasteful.

## Run

Python 3.10+; no external packages needed.

```bash
python autopay_audit.py sample_transactions.csv --output sample_report.md
python -m unittest -v
```

[View the generated sample report](sample_report.md).

## Workflow

1. Read a CSV ledger with a unique transaction ID and a known mandate ID.
2. Record whether the service is wanted, unwanted or uncertain at mandate level.
3. Validate input structure and consistency.
4. Group and sum gross debits and refunds by mandate, month and review status.
5. Review any uncertain or unwanted mandates manually.

| Field | Meaning |
|---|---|
| transaction_id | Unique transaction identifier |
| date | ISO date (YYYY-MM-DD) |
| mandate_id | User-verified recurring-payment mandate |
| merchant | Display name |
| kind | debit or refund |
| amount | Positive INR amount, up to two decimal places |
| review_status | wanted, unwanted or uncertain |

The same mandate must have a consistent merchant and review state across the selected ledger.

## Skills demonstrated

Digital payment research, financial awareness, transaction categorization, data validation, reconciliation, Python CSV processing, reporting, testing and responsible interpretation.

## Limitations

User review status is an input, not a conclusion inferred by the program. The example cannot establish fraud, unauthorized payments, causal relationships or actual financial leakage. Refunds may concern earlier periods. It never connects to banks, cancels subscriptions or initiates payments. It is not a substitute for official transaction and mandate records.

## Files

- `autopay_audit.py` — transaction validation and audit report.
- `sample_transactions.csv` — synthetic ledger across three months.
- `test_autopay_audit.py` — validation and reconciliation tests.
- `sample_report.md` — generated sample output.
