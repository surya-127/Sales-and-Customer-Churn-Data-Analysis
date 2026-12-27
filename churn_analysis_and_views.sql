-- ==========================================================
-- 1. DATA INTEGRITY & SCHEMA VALIDATION (100% Accuracy Check)
-- ==========================================================
SELECT 
    (SELECT COUNT(*) FROM clean_customers) AS total_customers,
    (SELECT COUNT(DISTINCT customer_id) FROM clean_customers) AS unique_customers,
    (SELECT COUNT(*) FROM clean_transactions t 
     LEFT JOIN clean_customers c ON t.customer_id = c.customer_id 
     WHERE c.customer_id IS NULL) AS orphaned_transactions;

-- ==========================================================
-- 2. CREATE ANALYTICAL VIEW FOR POWER BI AUTOMATION
-- ==========================================================
CREATE OR REPLACE VIEW vw_customer_churn_master AS
WITH CustomerSummary AS (
    SELECT 
        c.customer_id,
        c.gender,
        c.age,
        c.region,
        c.signup_date,
        s.plan_type,
        s.contract_length,
        s.monthly_charges,
        s.payment_method,
        COUNT(t.txn_id) AS total_transactions,
        COALESCE(SUM(t.amount_paid), 0) AS total_revenue,
        COALESCE(SUM(t.support_tickets), 0) AS total_support_tickets,
        MAX(t.churn_flag) AS is_churned,
        MAX(t.churn_reason) AS primary_churn_reason
    FROM clean_customers c
    INNER JOIN clean_subscriptions s ON c.customer_id = s.customer_id
    LEFT JOIN clean_transactions t ON c.customer_id = t.customer_id
    GROUP BY 
        c.customer_id, c.gender, c.age, c.region, c.signup_date,
        s.plan_type, s.contract_length, s.monthly_charges, s.payment_method
)
SELECT 
    *,
    CASE 
        WHEN monthly_charges >= 100 AND total_support_tickets >= 3 THEN 'High Value - Critical Churn Risk'
        WHEN monthly_charges >= 100 THEN 'High Value - Loyal'
        WHEN contract_length = 'Month-to-Month' AND total_support_tickets >= 2 THEN 'At-Risk Short Term'
        ELSE 'Standard Retention'
    END AS customer_segment,
    RANK() OVER (PARTITION BY region ORDER BY total_revenue DESC) AS regional_revenue_rank
FROM CustomerSummary;

-- ==========================================================
-- 3. EXECUTIVE SUMMARY QUERY: CHURN DRIVERS BY SEGMENT
-- ==========================================================
SELECT 
    customer_segment,
    COUNT(customer_id) AS total_customers,
    ROUND(SUM(total_revenue), 2) AS segment_revenue,
    ROUND(AVG(total_support_tickets), 2) AS avg_tickets,
    ROUND(100.0 * SUM(is_churned) / COUNT(customer_id), 2) AS churn_rate_pct
FROM vw_customer_churn_master
GROUP BY customer_segment
ORDER BY churn_rate_pct DESC;
