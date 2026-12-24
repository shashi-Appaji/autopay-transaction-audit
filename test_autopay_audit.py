import tempfile
import unittest
from decimal import Decimal
from pathlib import Path
from autopay_audit import load_ledger, summarize, report

HERE = Path(__file__).parent


class AuditTests(unittest.TestCase):
    def test_sample_totals(self):
        rows = load_ledger(HERE / "sample_transactions.csv")
        mandates, months, totals, status = summarize(rows)
        self.assertEqual(len(mandates), 4)
        self.assertEqual(len(months), 3)
        self.assertEqual(totals["refund"], Decimal("299.00"))
        self.assertEqual(status["unwanted"], Decimal("598.00"))
        self.assertEqual(status["uncertain"], Decimal("1497.00"))
        self.assertEqual(totals["net"], sum(status.values()))
        self.assertIn("not confirmed leakage", report(rows))

    def test_duplicate_record(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "duplicate.csv"
            raw = (HERE / "sample_transactions.csv").read_text()
            p.write_text(raw + raw.splitlines()[1] + "\n")
            with self.assertRaisesRegex(ValueError, "Duplicate"):
                load_ledger(p)

    def test_inconsistent_review_state(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "inconsistent.csv"
            raw = (HERE / "sample_transactions.csv").read_text()
            p.write_text(raw.replace("T005,2026-11-01,M01,Fictional Cloud Storage,debit,199.00,wanted",
                                     "T005,2026-11-01,M01,Fictional Cloud Storage,debit,199.00,unwanted"))
            with self.assertRaisesRegex(ValueError, "Inconsistent"):
                load_ledger(p)


if __name__ == "__main__":
    unittest.main()
