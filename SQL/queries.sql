-- =========================================================
-- BLUESTOCK MUTUAL FUND ANALYTICS
-- DAY 2: 10 ANALYTICAL SQL QUERIES
-- Database: SQLite
-- =========================================================


-- 1. TOP 5 FUNDS BY AUM
-- Identify top 5 mutual funds based on Assets Under Management.

SELECT
    scheme_name,
    fund_house,
    aum_crore
FROM fact_performance
ORDER BY aum_crore DESC
LIMIT 5;


-- 2. AVERAGE NAV PER MONTH
-- Calculate monthly average NAV for each mutual fund.

SELECT
    amfi_code,
    strftime('%Y-%m', date) AS month,
    ROUND(AVG(nav), 2) AS average_nav
FROM fact_nav
GROUP BY amfi_code, strftime('%Y-%m', date)
ORDER BY amfi_code, month;


-- 3. SIP YEAR-OVER-YEAR GROWTH
-- Analyze monthly SIP inflow and YoY growth.

SELECT
    month,
    sip_inflow_crore,
    yoy_growth_pct
FROM fact_sip
ORDER BY month;


-- 4. TRANSACTIONS BY STATE
-- Calculate total transactions and investment amount by state.

SELECT
    state,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount_inr), 2) AS total_amount_inr
FROM fact_transactions
GROUP BY state
ORDER BY total_amount_inr DESC;


-- 5. FUNDS WITH EXPENSE RATIO BELOW 1%
-- Identify low expense ratio mutual funds.

SELECT
    amfi_code,
    scheme_name,
    fund_house,
    expense_ratio_pct
FROM dim_fund
WHERE expense_ratio_pct < 1.0
ORDER BY expense_ratio_pct ASC;


-- 6. TOP 10 FUNDS BY 3-YEAR RETURNS
-- Identify funds with the highest 3-year returns.

SELECT
    scheme_name,
    fund_house,
    return_3yr_pct
FROM fact_performance
ORDER BY return_3yr_pct DESC
LIMIT 10;


-- 7. CATEGORY-WISE AUM
-- Calculate total AUM for each mutual fund category.

SELECT
    category,
    ROUND(SUM(aum_crore), 2) AS total_aum_crore
FROM fact_performance
GROUP BY category
ORDER BY total_aum_crore DESC;


-- 8. MONTHLY TRANSACTION ANALYSIS
-- Calculate monthly transaction count and investment amount.

SELECT
    strftime('%Y-%m', transaction_date) AS month,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount_inr), 2) AS total_amount_inr
FROM fact_transactions
GROUP BY strftime('%Y-%m', transaction_date)
ORDER BY month;


-- 9. TOP 10 STOCKS BY PORTFOLIO WEIGHT
-- Identify stocks with the highest portfolio allocation.

SELECT
    stock_symbol,
    stock_name,
    sector,
    ROUND(AVG(weight_pct), 2) AS average_weight_pct
FROM fact_portfolio_holdings
GROUP BY stock_symbol, stock_name, sector
ORDER BY average_weight_pct DESC
LIMIT 10;


-- 10. BENCHMARK INDEX PERFORMANCE
-- Calculate percentage change in benchmark index values.

WITH benchmark_data AS (
    SELECT
        index_name,
        date,
        close_value,
        FIRST_VALUE(close_value) OVER (
            PARTITION BY index_name
            ORDER BY date
        ) AS first_value,
        LAST_VALUE(close_value) OVER (
            PARTITION BY index_name
            ORDER BY date
            ROWS BETWEEN UNBOUNDED PRECEDING
            AND UNBOUNDED FOLLOWING
        ) AS last_value
    FROM fact_benchmark
)

SELECT DISTINCT
    index_name,
    ROUND(first_value, 2) AS starting_value,
    ROUND(last_value, 2) AS ending_value,
    ROUND(
        ((last_value - first_value) / first_value) * 100,
        2
    ) AS percentage_change
FROM benchmark_data
ORDER BY percentage_change DESC;


-- =========================================================
-- END OF ANALYTICAL SQL QUERIES
-- =========================================================