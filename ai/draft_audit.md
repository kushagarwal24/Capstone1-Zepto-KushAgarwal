# D2 Audit of the AI draft

The draft was asked for the 2024 Diwali-week uplift by category. It was run unchanged on the raw tables. It has seven defects.

## Result of the draft

| Category | diwali_week_units | base_units | uplift |
|---|---|---|---|
| Beverages | 3,415 | 3,036 | 1.12 |
| Diyas & Decor | 1,905 | 1,280 | 1.49 |
| Dry Fruits | 1,953 | 1,192 | 1.64 |
| Snacks | 4,829 | 3,545 | 1.36 |
| Staples | 4,112 | 4,034 | 1.02 |
| Sweets | 2,362 | 1,600 | 1.48 |

## Defects

### Defect 1: wrong week

The draft uses week 95 as Diwali week.

```sql
SELECT DISTINCT week_no, week_start, festival_label
FROM calendar
WHERE week_no IN (95, 96);
```

| week_no | week_start | festival_label |
|---|---|---|
| 95 | 2024-10-21 | Diwali run-up |
| 96 | 2024-10-28 | Diwali |

**Fix:** use week 96.

### Defect 2: festive weeks left in the base

The request said to exclude festive weeks. The draft has no such filter.

```sql
SELECT DISTINCT week_no, festival_label
FROM calendar
WHERE week_no BETWEEN 83 AND 94 AND is_festive_week = 1;
```

| week_no | festival_label |
|---|---|
| 86 | Raksha Bandhan |
| 88 | Ganesh Chaturthi |
| 92 | Navratri |
| 93 | Navratri |

Four of the 12 base weeks are festive. **Fix:** add `is_festive_week = 0`.

### Defect 3: wrong 12-week window

The 12 weeks before week 96 are 84 to 95. The draft uses 83 to 94, so it includes week 83 (starting 2024-07-29), which is 13 weeks before Diwali. **Fix:** `BETWEEN 84 AND 95`. Week 95 is then removed by the festive filter, which leaves 7 base weeks.

### Defect 4: rows lost in the join

Some raw sku_id values are lower case or end with a space. They match nothing in sku_master, so the INNER JOIN drops them without a warning.

```sql
SELECT COUNT(*) AS rows_lost, SUM(d.units_sold) AS units_lost
FROM raw_daily_sales AS d
INNER JOIN calendar AS c ON d.sale_date = c.date
WHERE c.week_no = 95
  AND d.sku_id NOT IN (SELECT sku_id FROM sku_master);
```

Result: 13 of the 210 rows in week 95 are lost, with 1,104 units. In weeks 83 to 94, 175 rows are lost. In the whole file, 2,149 rows are lost. **Fix:** use the cleaned table, where sku_id is stripped and uppercase.

### Defect 5: an entry error in the base

```sql
SELECT c.week_no, d.sale_date, d.sku_id, d.units_sold
FROM raw_daily_sales AS d
INNER JOIN calendar AS c ON d.sale_date = c.date
WHERE d.units_sold > 1000 AND c.week_no BETWEEN 83 AND 95;
```

| week_no | sale_date | sku_id | units_sold |
|---|---|---|---|
| 91 | 2024-09-28 | SKU012 | 4,347 |

This one value adds 4,347 / 12 = 362 units to the Diyas & Decor base, taking it from 918 to 1,280. **Fix:** use the cleaned table, where values above 1,000 are blank.

### Defect 6: blank days counted as zero

`SUM(units_sold)` skips a blank day, which has the same effect as counting it as 0.

```sql
SELECT COUNT(*) AS blank_days
FROM raw_daily_sales AS d
INNER JOIN calendar AS c ON d.sale_date = c.date
WHERE d.units_sold IS NULL AND c.week_no BETWEEN 83 AND 95;
```

Result: 22 blank days. **Fix:** use weekly_units, which is 7 x the average of the recorded days (R1).

### Defect 7: duplicate rows counted twice

```sql
SELECT d.sale_date, d.sku_id, d.units_sold, COUNT(*) AS copies
FROM raw_daily_sales AS d
INNER JOIN calendar AS c ON d.sale_date = c.date
WHERE c.week_no BETWEEN 83 AND 95
GROUP BY d.sale_date, d.sku_id, d.units_sold, d.selling_price
HAVING COUNT(*) > 1;
```

Result: SKU027 on 2024-10-02 (75 units) appears twice. The whole file has 50 duplicate rows. **Fix:** use the cleaned table, where duplicates are removed.

## Corrected query

```sql
WITH wk AS (
    SELECT s.category, w.week_no, w.is_festive_week, SUM(w.weekly_units) AS units
    FROM weekly_demand AS w
    INNER JOIN sku_master AS s ON w.sku_id = s.sku_id
    GROUP BY s.category, w.week_no, w.is_festive_week
),
base AS (
    SELECT category, AVG(units) AS base_units, COUNT(*) AS n_weeks
    FROM wk
    WHERE week_no BETWEEN 84 AND 95 AND is_festive_week = 0
    GROUP BY category
)
SELECT w.category, ROUND(w.units, 0) AS diwali_week_units,
       ROUND(b.base_units, 0) AS base_units, b.n_weeks,
       ROUND(w.units / b.base_units, 2) AS uplift
FROM wk AS w
INNER JOIN base AS b ON w.category = b.category
WHERE w.week_no = 96
ORDER BY w.category;
```

## Before and after

| Category | Diwali units, draft | Diwali units, corrected | Base, draft | Base, corrected | Uplift, draft | Uplift, corrected |
|---|---|---|---|---|---|---|
| Beverages | 3,415 | 3,970 | 3,036 | 3,383 | 1.12 | 1.17 |
| Diyas & Decor | 1,905 | 3,033 | 1,280 | 942 | 1.49 | 3.22 |
| Dry Fruits | 1,953 | 2,689 | 1,192 | 1,184 | 1.64 | 2.27 |
| Snacks | 4,829 | 6,813 | 3,545 | 3,683 | 1.36 | 1.85 |
| Staples | 4,112 | 5,162 | 4,034 | 4,060 | 1.02 | 1.27 |
| Sweets | 2,362 | 3,670 | 1,600 | 1,493 | 1.48 | 2.46 |

**Why the values differ.** The draft measured the run-up week instead of Diwali week and compared it with a base that contained festive weeks and, for Diyas & Decor, a 4,347-unit entry error. Both understate the uplift, most of all for Diyas & Decor (1.49 against 3.22).
