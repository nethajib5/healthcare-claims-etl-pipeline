
-- 1. Overall Claims Overview

SELECT
    COUNT(*) AS total_claims,
    COUNT(DISTINCT claim_id) AS unique_claims,
    ROUND(SUM(billed_amount), 2) AS total_billed_amount,
    ROUND(SUM(paid_amount), 2) AS total_paid_amount,
    ROUND(SUM(billed_amount - paid_amount), 2) AS outstanding_amount
FROM claims;

-- 2. Provider Performance Analysis

SELECT
    provider_id,
    COUNT(*) AS total_claims,
    ROUND(SUM(billed_amount), 2) AS total_billed,
    ROUND(SUM(paid_amount), 2) AS total_paid,
    ROUND(AVG(paid_amount), 2) AS average_payment
FROM claims
GROUP BY provider_id
ORDER BY total_billed DESC;

-- 3. Payment Status Analysis

SELECT
    UPPER(TRIM(status)) AS payment_status,
    COUNT(*) AS total_claims,
    ROUND(SUM(billed_amount), 2) AS total_billed,
    ROUND(SUM(paid_amount), 2) AS total_paid,
    ROUND(AVG(paid_amount), 2) AS average_paid
FROM claims
GROUP BY UPPER(TRIM(status))
ORDER BY total_claims DESC;

-- 4. Monthly Claims Trend

SELECT
    strftime('%Y-%m', service_date) AS claim_month,
    COUNT(*) AS total_claims,
    ROUND(SUM(billed_amount), 2) AS total_billed,
    ROUND(SUM(paid_amount), 2) AS total_paid
FROM claims
WHERE date(service_date) IS NOT NULL
GROUP BY strftime('%Y-%m', service_date)
ORDER BY claim_month;

-- 5. Outstanding Payments Analysis

SELECT
    claim_id,
    provider_id,
    billed_amount,
    paid_amount,
    ROUND(billed_amount - paid_amount, 2) AS outstanding_amount
FROM claims
WHERE billed_amount > paid_amount
ORDER BY outstanding_amount DESC
LIMIT 20;

