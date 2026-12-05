-- Query 1: Monthly valid transaction volume and active users by county (JOIN + GROUP BY)
SELECT
    strftime('%Y-%m', t.txn_date) AS txn_month,
    u.county,
    COUNT(t.txn_id) AS txn_count,
    COUNT(DISTINCT t.user_id) AS active_users,
    ROUND(SUM(t.amount), 2) AS total_volume_kes
FROM transactions t
JOIN users u ON t.user_id = u.user_id
WHERE t.txn_date >= u.signup_date
GROUP BY strftime('%Y-%m', t.txn_date), u.county
ORDER BY txn_month, total_volume_kes DESC;

-- Query 2: High-value acquisition channels with at least 300 valid transactions (JOIN + GROUP BY + HAVING)
SELECT
    u.acquisition_channel,
    COUNT(DISTINCT u.user_id) AS total_users,
    COUNT(t.txn_id) AS valid_txns,
    ROUND(SUM(t.amount), 2) AS total_volume_kes,
    ROUND(AVG(t.amount), 2) AS avg_txn_kes
FROM users u
LEFT JOIN transactions t
    ON u.user_id = t.user_id
   AND t.txn_date >= u.signup_date
GROUP BY u.acquisition_channel
HAVING COUNT(t.txn_id) >= 300
ORDER BY total_volume_kes DESC;

-- Query 3: Product mix performance and share of valid transaction volume (GROUP BY + Window Function)
SELECT
    t.product,
    COUNT(t.txn_id) AS txn_count,
    COUNT(DISTINCT t.user_id) AS unique_users,
    ROUND(SUM(t.amount), 2) AS product_volume_kes,
    ROUND(100.0 * SUM(t.amount) / SUM(SUM(t.amount)) OVER (), 2) AS share_of_total_volume_pct
FROM transactions t
GROUP BY t.product
ORDER BY product_volume_kes DESC;

-- Query 4: Month-over-month transaction volume and growth rate (Window Function LAG)
WITH monthly_txns AS (
    SELECT
        strftime('%Y-%m', txn_date) AS txn_month,
        COUNT(txn_id) AS txn_count,
        ROUND(SUM(amount), 2) AS monthly_volume_kes
    FROM transactions
    GROUP BY strftime('%Y-%m', txn_date)
)
SELECT
    txn_month,
    txn_count,
    monthly_volume_kes,
    LAG(monthly_volume_kes) OVER (ORDER BY txn_month) AS prev_month_volume_kes,
    ROUND(
        100.0 * (monthly_volume_kes - LAG(monthly_volume_kes) OVER (ORDER BY txn_month))
        / NULLIF(LAG(monthly_volume_kes) OVER (ORDER BY txn_month), 0),
        2
    ) AS mom_growth_pct
FROM monthly_txns
ORDER BY txn_month;

-- Query 5: Onboarding experiment conversion rates by group and county (JOIN + GROUP BY)
SELECT
    e.group AS experiment_group,
    u.county,
    COUNT(*) AS enrolled_users,
    SUM(e.converted) AS converted_users,
    ROUND(100.0 * AVG(e.converted), 2) AS conversion_rate_pct
FROM experiment e
JOIN users u ON e.user_id = u.user_id
GROUP BY e.group, u.county
ORDER BY e.group, conversion_rate_pct DESC;

-- Query 6: Repeat power users with 5 or more valid transactions and rank by spend (JOIN + GROUP BY + HAVING + RANK)
SELECT
    u.user_id,
    u.county,
    u.acquisition_channel,
    COUNT(t.txn_id) AS valid_txn_count,
    ROUND(SUM(t.amount), 2) AS lifetime_spend_kes,
    RANK() OVER (ORDER BY SUM(t.amount) DESC) AS spend_rank
FROM users u
JOIN transactions t ON u.user_id = t.user_id
GROUP BY u.user_id, u.county, u.acquisition_channel
HAVING COUNT(t.txn_id) >= 5
ORDER BY spend_rank, lifetime_spend_kes DESC
LIMIT 25;
