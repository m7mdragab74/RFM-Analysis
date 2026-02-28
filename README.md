🛍️ Customer Segmentation using RFM Analysis

Dataset: Online Retail II (UCI)

📌 Project Overview

This project performs Customer Segmentation using the RFM (Recency, Frequency, Monetary) model on the Online Retail II dataset.

The objective is to analyze customer purchasing behavior and classify them into meaningful business segments to support marketing strategies and revenue optimization.

📊 Dataset Information

1,067,371 transactions

8 columns (Invoice, StockCode, Description, Quantity, InvoiceDate, Price, Customer ID, Country)

824,364 valid customer transactions after cleaning

🧹 Data Cleaning & Preprocessing

Removed missing Customer IDs

Converted InvoiceDate to datetime

Created TotalPrice column

Removed negative quantities (returns)

Aggregated data at Customer level

📐 RFM Feature Engineering

Recency → Days since last purchase

Frequency → Number of purchases

Monetary → Total spending

Customers were scored using quartiles (1–4 scale).

🧠 Segmentation Logic

Customers were classified into:

🏆 Champions

💎 Loyal Customers

💰 Big Spenders

🌱 Potential Loyalists

⚠ At Risk

👥 Others

📈 Key Insights

Big Spenders have the highest average spending (~10,665)

Champions are highly frequent and recent customers

Others represent the largest segment but low average spending

Losing 20% of Big Spenders could significantly impact revenue

📊 Visualizations

Customer Segments Distribution

Average Spending per Segment

RFM Summary Analysis

🎯 Business Recommendations
Segment	Strategy
Champions	VIP rewards & early access
Loyal Customers	Loyalty programs
Big Spenders	Personalized premium offers
Potential Loyalists	Encourage second purchase
At Risk	Re-engagement campaigns
Others	Basic promotions & upselling
🛠 Tools & Technologies

Python

Pandas

NumPy

Matplotlib

Seaborn

🚀 Conclusion

RFM analysis provides actionable business insights that help optimize marketing strategies and maximize revenue retention.
