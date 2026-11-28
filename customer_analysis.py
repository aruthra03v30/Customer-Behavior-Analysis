"""Customer behaviour analysis from a transaction CSV (Python standard library only)."""
from __future__ import annotations
import argparse, csv, json
from collections import Counter, defaultdict
from pathlib import Path

REQUIRED = {"customer_id", "order_id", "order_date", "category", "amount"}

def analyze(path: str | Path) -> dict:
    with Path(path).open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        missing = REQUIRED - set(reader.fieldnames or [])
        if missing:
            raise ValueError("Missing CSV columns: " + ", ".join(sorted(missing)))
        rows=[]
        for line, row in enumerate(reader, start=2):
            try:
                amount=float(row["amount"])
                if amount < 0: raise ValueError("negative amount")
            except (TypeError, ValueError) as exc:
                raise ValueError(f"Invalid amount on line {line}") from exc
            if not row["customer_id"].strip() or not row["order_id"].strip():
                continue
            rows.append({**row, "amount_value": amount})
    if not rows: raise ValueError("No valid transactions found")
    customer_orders=defaultdict(set); customer_spend=Counter(); categories=Counter(); monthly=Counter()
    for row in rows:
        cid=row["customer_id"].strip(); customer_orders[cid].add(row["order_id"].strip())
        customer_spend[cid]+=row["amount_value"]; categories[row["category"].strip()]+=row["amount_value"]
        monthly[row["order_date"][:7]]+=row["amount_value"]
    total=sum(r["amount_value"] for r in rows); unique=len(customer_orders)
    repeat=sum(1 for orders in customer_orders.values() if len(orders)>1)
    return {
      "total_transactions":len(rows), "unique_customers":unique,
      "total_revenue":round(total,2), "average_order_value":round(total/len(rows),2),
      "repeat_customers":repeat,
      "repeat_customer_rate_percent":round(repeat/unique*100,2) if unique else 0,
      "revenue_by_category":dict(categories.most_common()),
      "monthly_revenue":dict(sorted(monthly.items())),
      "top_customers":[{"customer_id":cid,"spend":round(spend,2)} for cid,spend in customer_spend.most_common(10)]
    }

def main():
    p=argparse.ArgumentParser(description="Summarize customer transactions")
    p.add_argument("--input",default="data/sample_customers.csv"); p.add_argument("--output",default="outputs/customer_summary.json")
    a=p.parse_args()
    try: result=analyze(a.input)
    except (OSError,ValueError) as e: p.error(str(e))
    out=Path(a.output); out.parent.mkdir(parents=True,exist_ok=True); out.write_text(json.dumps(result,indent=2),encoding="utf-8")
    print(json.dumps(result,indent=2)); print(f"\\nSaved report to {out}")
if __name__=="__main__": main()
