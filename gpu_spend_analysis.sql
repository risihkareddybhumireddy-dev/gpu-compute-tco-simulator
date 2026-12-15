-- GPU Compute Spend & Effective Hourly Rate Analysis
-- Analyzes daily cluster usage logs across vendors (AWS, CoreWeave) and GPU SKUs (H100, H200)

-- 1. Total Hours, Total Spend, and Weighted Effective Hourly Rate by Vendor & GPU Type
SELECT
    vendor,
    gpu_type,
    COUNT(DISTINCT usage_date) AS active_days,
    SUM(hours_used) AS total_gpu_hours,
    SUM(cost) AS total_spend_usd,
    ROUND(SUM(cost) * 1.0 / NULLIF(SUM(hours_used), 0), 2) AS realized_hourly_rate_usd
FROM gpu_usage_logs
GROUP BY vendor, gpu_type
ORDER BY total_spend_usd DESC;

-- 2. Vendor Share of Total Compute Spend (%) using Window Functions
SELECT
    vendor,
    SUM(hours_used) AS vendor_hours,
    SUM(cost) AS vendor_spend_usd,
    ROUND(
        100.0 * SUM(cost) / SUM(SUM(cost)) OVER (),
        2
    ) AS pct_of_total_spend
FROM gpu_usage_logs
GROUP BY vendor
ORDER BY vendor_spend_usd DESC;

-- 3. Daily Burn Rate & Rolling 3-Day Cumulative Spend
SELECT
    usage_date,
    vendor,
    gpu_type,
    cost AS daily_spend_usd,
    SUM(cost) OVER (
        PARTITION BY vendor
        ORDER BY usage_date
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ) AS cumulative_vendor_spend_usd
FROM gpu_usage_logs
ORDER BY usage_date, vendor;
