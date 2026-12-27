import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

np.random.seed(42)
random.seed(42)

NUM_CUSTOMERS = 10500
customer_ids = [f"CUST-{10000 + i}" for i in range(NUM_CUSTOMERS)]
regions = ['North', 'South', 'East', 'West', ' north ', 'SOUTH', None]
genders = ['Male', 'Female', 'Non-Binary', 'M', 'F', None]
signup_dates = [datetime(2023, 1, 1) + timedelta(days=random.randint(0, 1000)) for _ in range(NUM_CUSTOMERS)]

df_customers = pd.DataFrame({
    'customer_id': customer_ids,
    'gender': np.random.choice(genders, NUM_CUSTOMERS, p=[0.44, 0.44, 0.04, 0.03, 0.03, 0.02]),
    'age': np.random.randint(18, 75, NUM_CUSTOMERS),
    'region': np.random.choice(regions, NUM_CUSTOMERS, p=[0.23, 0.23, 0.22, 0.22, 0.04, 0.04, 0.02]),
    'signup_date': [d.strftime('%Y-%m-%d') if random.random() > 0.02 else d.strftime('%d/%m/%Y') for d in signup_dates]
})
df_customers = pd.concat([df_customers, df_customers.sample(150, random_state=42)], ignore_index=True)

plans = ['Basic', 'Pro', 'Enterprise']
contracts = ['Month-to-Month', '1-Year', '2-Year']
payments = ['Credit Card', 'Bank Transfer', 'UPI / Digital Wallet', 'Electronic Check']
plan_choices = np.random.choice(plans, NUM_CUSTOMERS, p=[0.50, 0.35, 0.15])
contract_choices = np.random.choice(contracts, NUM_CUSTOMERS, p=[0.55, 0.25, 0.20])

monthly_charges = []
for p in plan_choices:
    charge = round(random.uniform(25, 45), 2) if p == 'Basic' else (round(random.uniform(60, 95), 2) if p == 'Pro' else round(random.uniform(120, 250), 2))
    if random.random() < 0.003:
        charge = -charge
    monthly_charges.append(charge)

df_subscriptions = pd.DataFrame({
    'sub_id': [f"SUB-{50000 + i}" for i in range(NUM_CUSTOMERS)],
    'customer_id': customer_ids,
    'plan_type': plan_choices,
    'contract_length': contract_choices,
    'monthly_charges': monthly_charges,
    'payment_method': np.random.choice(payments, NUM_CUSTOMERS)
})

txn_records = []
for i in range(12500):
    idx = random.randint(0, NUM_CUSTOMERS - 1)
    cid = customer_ids[idx]
    contract = contract_choices[idx]
    charge = abs(monthly_charges[idx])
    tickets = np.random.poisson(1.2)
    churn_prob = 0.08 + (0.22 if contract == 'Month-to-Month' else 0) + (0.35 if tickets >= 3 else 0) + (0.15 if charge > 100 and tickets >= 2 else 0)
    is_churned = 1 if random.random() < min(churn_prob, 0.85) else 0
    reason = np.random.choice(['High Pricing', 'Poor Support', 'Competitor Offer', 'Low Usage']) if is_churned == 1 else None
    txn_records.append({
        'txn_id': f"TXN-{900000 + i}",
        'customer_id': cid,
        'billing_date': (datetime(2025, 1, 1) + timedelta(days=random.randint(0, 364))).strftime('%Y-%m-%d'),
        'amount_paid': charge if random.random() > 0.01 else None,
        'support_tickets': tickets,
        'churn_flag': is_churned,
        'churn_reason': reason
    })

df_transactions = pd.DataFrame(txn_records)
df_customers.to_csv('raw_customers.csv', index=False)
df_subscriptions.to_csv('raw_subscriptions.csv', index=False)
df_transactions.to_csv('raw_transactions.csv', index=False)
