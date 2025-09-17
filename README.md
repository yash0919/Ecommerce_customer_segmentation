# E-commerce Customer Segmentation (RFM) - Yash Sharma

This project performs **RFM (Recency, Frequency, Monetary)** customer segmentation on e-commerce transaction data.
It demonstrates SQL aggregation, Python processing (Pandas), and visualization (Matplotlib) and is ready to be showcased
in a portfolio or GitHub.

## Dataset
- `data/ecommerce_transactions.csv` - synthetic dataset with 5000 orders and 800 customers.
- Fields: OrderID, OrderDate, CustomerID, Product, Quantity, UnitPrice, OrderAmount, City, PaymentMethod

## How to run (Python)
```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python src/rfm_analysis.py
```

Outputs will be written to the `reports/` folder:
- `rfm_summary.csv` - RFM scores and segments per customer
- `top_customers.csv` - top 20 customers by monetary value
- `segment_counts.png`, `avg_monetary_by_segment.png` - charts

## SQL
See `sql/queries.sql` for example MySQL queries for revenue aggregation and RFM prep.

## What to include in your resume
- Performed RFM analysis to segment customers into Champions, Loyal, Potential, At Risk, and Churn.
- Identified high-value customers and visualized segment-level revenue contribution.
- Tools: Python (Pandas), MySQL (SQL), Matplotlib, Excel/Tableau (optional)