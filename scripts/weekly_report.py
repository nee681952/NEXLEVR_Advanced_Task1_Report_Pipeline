
from pathlib import Path
import pandas as pd

# Project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# File paths
DATA_FILE = BASE_DIR / "data" / "weekly_sales.csv"
REPORT_DIR = BASE_DIR / "reports"
REPORT_FILE = REPORT_DIR / "weekly_sales_report.csv"

# Create reports folder if it doesn't exist
REPORT_DIR.mkdir(exist_ok=True)

# Load sales data
df = pd.read_csv(DATA_FILE)

# Convert order date to date format
df["order_date"] = pd.to_datetime(df["order_date"])

# Calculate sales revenue
df["revenue"] = df["quantity"] * df["unit_price"]

# Generate summary report
summary = (
    df.groupby("category", as_index=False)
    .agg(
        total_quantity=("quantity", "sum"),
        total_revenue=("revenue", "sum"),
        total_orders=("order_id", "count"),
    )
)

# Sort by revenue
summary = summary.sort_values(
    by="total_revenue",
    ascending=False
)

# Save report
summary.to_csv(REPORT_FILE, index=False)

print("Weekly sales report generated successfully!")
print(f"Report saved to: {REPORT_FILE}")
print()
print(summary)
