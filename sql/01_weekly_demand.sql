-- A2: What is the weekly demand of each SKU?
-- R1: weekly_units = 7 x the average of the non-blank daily units_sold.
-- AVG skips blank (NULL) values, so an unrecorded day is never counted as 0.
SELECT
    d.sku_id,
    c.week_no,
    c.week_start,
    c.is_festive_week,
    c.festival_label,
    7 * AVG(d.units_sold) AS weekly_units,
    d.price_inr
FROM clean_daily_sales AS d
INNER JOIN calendar AS c
    ON d.sale_date = c.date
GROUP BY
    d.sku_id,
    c.week_no,
    c.week_start,
    c.is_festive_week,
    c.festival_label,
    d.price_inr
ORDER BY
    d.sku_id,
    c.week_no;
