-- B3: Which 3 SKUs of each category have the highest 4-week forecast value in INR,
-- and what share of their category's value does each one hold?
WITH sku_value AS (
    SELECT
        s.category,
        f.sku_id,
        s.sku_name,
        SUM(f.value_inr) AS value_4w_inr
    FROM forecast_next4w AS f
    INNER JOIN sku_master AS s
        ON f.sku_id = s.sku_id
    GROUP BY s.category, f.sku_id, s.sku_name
),
ranked AS (
    SELECT
        category,
        sku_id,
        sku_name,
        value_4w_inr,
        RANK() OVER (PARTITION BY category ORDER BY value_4w_inr DESC) AS category_rank,
        100.0 * value_4w_inr / SUM(value_4w_inr) OVER (PARTITION BY category) AS share_pct
    FROM sku_value
)
SELECT
    category,
    category_rank,
    sku_id,
    sku_name,
    CAST(ROUND(value_4w_inr) AS INTEGER) AS value_4w_inr,
    ROUND(share_pct, 1) AS share_pct
FROM ranked
WHERE category_rank <= 3
ORDER BY category, category_rank;
