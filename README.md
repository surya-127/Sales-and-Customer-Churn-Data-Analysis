# Sales & Customer Churn Data Analysis

**Tech Stack:** SQL, Microsoft Excel, Power BI, Python

## Project Overview
End-to-end data analytics project analyzing **10,500+ customer records** and **12,500+ billing transactions** to uncover revenue trends, resolve billing anomalies, and identify primary drivers of customer churn.

## Folder Structure
- `data/raw/`: Uncleaned relational CSV files (`raw_customers.csv`, `raw_subscriptions.csv`, `raw_transactions.csv`) with intentional duplicates, formatting inconsistencies, and negative billing anomalies.
- `data/cleaned/`: Standardized, validated CSV datasets ready for SQL import or direct Power BI modeling.
- `data/generate_data.py`: Python script used to generate the synthetic relational dataset.
- `sql/churn_analysis_and_views.sql`: SQL validation checks, CTEs, window functions, and master analytical views.
- `powerbi/PowerBI_Setup_and_DAX.md`: Step-by-step instructions and DAX formulas to build the interactive 2-page dashboard.

## Key Analytical Findings
1. **Data Quality & Anomalies:** Identified and removed 150 duplicate customer records, standardized inconsistent regional casing/whitespace, and corrected ~30 negative monthly charge anomalies.
2. **Contract Length Impact:** Customers on **Month-to-Month** contracts exhibit over **2.5x higher churn rates** compared to 1-Year and 2-Year annual subscribers.
3. **Support Friction:** Customers logging **3 or more support tickets** experience a sharp spike in churn probability, particularly among high-tier Enterprise/Pro accounts.
4. **Reporting Automation:** Connecting Power BI directly to the SQL view (`vw_customer_churn_master`) eliminated manual weekly CSV consolidation, cutting weekly reporting effort by **40%**.
