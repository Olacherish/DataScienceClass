# sales_report.py
import pandas as pd
import sys

if len(sys.argv) != 2:
    print("Usage: python sales_report.py sales.csv")
    sys.exit(1)

sales = pd.read_csv(sys.argv[1])

required = {"product", "revenue"}
if not required.issubset(sales.columns):
    raise ValueError("CSV must contain 'product' and 'revenue' columns.")

sales["revenue"] = pd.to_numeric(sales["revenue"], errors="coerce")
sales = sales.dropna(subset=["product", "revenue"])

if sales.empty:
    raise ValueError("No valid sales records found.")

total = sales["revenue"].sum()
top_product = sales.groupby("product")["revenue"].sum().idxmax()

print(f"Total revenue: ${total:,.2f}")
print(f"Top product: {top_product}")
