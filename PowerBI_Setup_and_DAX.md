# Power BI Dashboard Setup & DAX Measures

## 1. Data Connection
- Open Power BI Desktop -> **Get Data** -> Select your SQL Database (or load `data/cleaned/*.csv`).
- Import `vw_customer_churn_master` and `clean_transactions`.
- Establish a `1-to-Many` relationship on `customer_id`.

## 2. Core DAX Measures
```dax
Total Revenue = SUM(clean_transactions[amount_paid])

Total Customers = DISTINCTCOUNT(vw_customer_churn_master[customer_id])

Churned Customers = CALCULATE([Total Customers], vw_customer_churn_master[is_churned] = 1)

Churn Rate % = DIVIDE([Churned Customers], [Total Customers], 0)

Revenue at Risk = CALCULATE([Total Revenue], vw_customer_churn_master[is_churned] = 1)
```

## 3. Recommended Dashboard Pages
- **Page 1: Executive Sales & Retention Overview**
  - KPI Cards: `Total Revenue`, `Total Customers`, `Churn Rate %`, `Revenue at Risk`
  - Line Chart: Monthly Revenue Trend (`billing_date` vs `Total Revenue`)
  - Clustered Bar Chart: Revenue by `plan_type` and `region`
- **Page 2: Churn Root-Cause Analysis**
  - 100% Stacked Bar Chart: `Churn Rate %` by `contract_length`
  - Scatter Plot: `total_support_tickets` vs `monthly_charges` (Legend: `is_churned`)
  - Donut Chart: `primary_churn_reason`
