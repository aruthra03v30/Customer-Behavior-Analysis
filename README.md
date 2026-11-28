# Customer Behavior Analysis

A runnable Python project that analyzes customer transaction data and produces a JSON summary of customer and sales behaviour.

> **Dataset note:** The included CSV is synthetic sample data created to demonstrate the analysis. Replace it with your own validated transaction dataset before presenting findings as real business results. The original project ZIP is preserved in this repository.

## Analysis included
- Total transactions, unique customers and total revenue.
- Average order value.
- Repeat customer count and repeat-customer rate.
- Revenue by product category.
- Monthly revenue trend.
- Top customers by total spend.

## Input CSV columns
`customer_id`, `order_id`, `order_date` (YYYY-MM-DD), `category`, and `amount`.

## Run locally
Requires Python 3.10 or newer. No external packages are required.

```bash
git clone https://github.com/aruthra03v30/Customer-Behavior-Analysis.git
cd Customer-Behavior-Analysis
python customer_analysis.py --input data/sample_customers.csv --output outputs/customer_summary.json
```

Run automated tests:

```bash
python -m unittest discover -s tests -v
```

## Project structure
- `customer_analysis.py` — analysis logic and command-line interface.
- `data/sample_customers.csv` — synthetic demonstration transactions.
- `tests/test_customer_analysis.py` — unit tests.
- `.github/workflows/python-tests.yml` — automated CI checks.
- `Customer_Behavior_Analysis_Project.zip` — original uploaded project archive.

## Method note
The repeat-customer rate is the percentage of customers with more than one distinct order ID in the supplied file. It is not a retention or cohort metric. Ensure order IDs and dates are clean before interpreting results.

## Author
**Aruthra V S** · [GitHub](https://github.com/aruthra03v30)


## 📊 Sample Dashboard

![Customer behavior dashboard](customer_behavior_dashboard.svg)

*This visual is generated from the nine-row synthetic sample CSV included in this repository. It demonstrates the chart layout and analysis workflow; it is not a result from the original project dataset.*
