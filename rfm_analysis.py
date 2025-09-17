import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt

BASE = Path(__file__).resolve().parents[1]
DATA = BASE / "data" / "ecommerce_transactions.csv"
REPORTS = BASE / "reports"
REPORTS.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA, parse_dates=["OrderDate"])
snapshot_date = df["OrderDate"].max() + pd.Timedelta(days=1)

# RFM calculation
rfm = df.groupby("CustomerID").agg({
    "OrderDate": lambda x: (snapshot_date - x.max()).days,
    "OrderID": "nunique",
    "OrderAmount": "sum"
}).reset_index().rename(columns={
    "OrderDate": "Recency",
    "OrderID": "Frequency",
    "OrderAmount": "Monetary"
})

# RFM scoring (1-5)
rfm["R_Score"] = pd.qcut(rfm["Recency"], 5, labels=[5,4,3,2,1]).astype(int)
rfm["F_Score"] = pd.qcut(rfm["Frequency"].rank(method='first'), 5, labels=[1,2,3,4,5]).astype(int)
rfm["M_Score"] = pd.qcut(rfm["Monetary"], 5, labels=[1,2,3,4,5]).astype(int)

rfm["RFM_Score"] = rfm["R_Score"].map(str) + rfm["F_Score"].map(str) + rfm["M_Score"].map(str)

# Simple segment mapping
def segment(row):
    score = row["R_Score"] + row["F_Score"] + row["M_Score"]
    if score >= 13:
        return "Champions"
    elif score >= 10:
        return "Loyal"
    elif score >= 7:
        return "Potential"
    elif score >= 5:
        return "At Risk"
    else:
        return "Churn"

rfm["Segment"] = rfm.apply(segment, axis=1)

# Save outputs
rfm.to_csv(REPORTS / "rfm_summary.csv", index=False)

# Merge with customer sample details (top customers)
top_customers = rfm.sort_values("Monetary", ascending=False).head(20)
top_customers.to_csv(REPORTS / "top_customers.csv", index=False)

# Plots
plt.figure(figsize=(6,4))
rfm["Segment"].value_counts().plot(kind='bar')
plt.title("Customer Counts by Segment")
plt.xlabel("Segment")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig(REPORTS / "segment_counts.png", dpi=200)
plt.close()

plt.figure(figsize=(6,4))
rfm.groupby("Segment")["Monetary"].mean().sort_values(ascending=False).plot(kind='bar')
plt.title("Average Monetary Value by Segment")
plt.xlabel("Segment")
plt.ylabel("Average Monetary")
plt.tight_layout()
plt.savefig(REPORTS / "avg_monetary_by_segment.png", dpi=200)
plt.close()

print("RFM analysis complete. Reports saved to:", REPORTS)