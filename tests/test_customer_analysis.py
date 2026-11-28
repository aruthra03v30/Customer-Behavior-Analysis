import unittest
import tempfile
from pathlib import Path
from customer_analysis import analyze

class CustomerAnalysisTests(unittest.TestCase):
    def test_kpis_and_repeat_customer_rate(self):
        data = """customer_id,order_id,order_date,category,amount
A,1,2026-01-01,Books,10
A,2,2026-01-02,Books,20
B,3,2026-01-03,Games,30
"""
        with tempfile.TemporaryDirectory() as directory:
            csv_path = Path(directory) / "data.csv"
            csv_path.write_text(data, encoding="utf-8")
            result = analyze(csv_path)
        self.assertEqual(result["total_transactions"], 3)
        self.assertEqual(result["unique_customers"], 2)
        self.assertEqual(result["total_revenue"], 60.0)
        self.assertEqual(result["repeat_customers"], 1)
        self.assertEqual(result["repeat_customer_rate_percent"], 50.0)

if __name__ == "__main__":
    unittest.main()
