# Recurring-payment review

**Synthetic example:** fictional merchants and transactions. No bank statements or personal data included.

- Records: 12; unique mandates: 4
- Gross debits: INR 3,789.00; refunds: INR 299.00
- Net recurring expenditure: INR 3,490.00

| User review state | Net amount | Meaning |
| --- | ---: | --- |
| Wanted | INR 1,395.00 | User wants the service |
| Unwanted | INR 598.00 | User marked service unwanted |
| Uncertain | INR 1,497.00 | Needs manual review; not confirmed leakage |

## Mandate-level review

| Mandate | Merchant | Status | Debits | Refunds | Net |
| --- | --- | --- | ---: | ---: | ---: |
| M03 | Fictional Fitness App | uncertain | INR 1,497.00 | INR 0.00 | INR 1,497.00 |
| M04 | Fictional Learning Platform | wanted | INR 798.00 | INR 0.00 | INR 798.00 |
| M02 | Fictional Streaming | unwanted | INR 897.00 | INR 299.00 | INR 598.00 |
| M01 | Fictional Cloud Storage | wanted | INR 597.00 | INR 0.00 | INR 597.00 |

## Monthly ledger totals

| Month | Debits | Refunds | Net |
| --- | ---: | ---: | ---: |
| 2026-10 | INR 1,396.00 | INR 0.00 | INR 1,396.00 |
| 2026-11 | INR 1,396.00 | INR 299.00 | INR 1,097.00 |
| 2026-12 | INR 997.00 | INR 0.00 | INR 997.00 |

## Review workflow

- Confirm whether each flagged service is currently wanted; automatic payment alone is not leakage.
- Check transaction history and refunds before interpreting spend.
- Review cancellation or mandate settings with the relevant provider if a service is unwanted.

Amounts reflect the selected ledger only. A refund may relate to an earlier period; negative net values are possible. This tool never cancels mandates, links to accounts or makes payments.
