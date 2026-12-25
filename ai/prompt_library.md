# AI prompt library

## D1 Prompt for the multiplier step (R2, R3, R4)

**Task**

Write one Python function, `festive_multipliers(origin)`, using pandas. It returns the average festive uplift for each pair of category and festival_label.

**Context**

`data/weekly_demand.csv` has one row per SKU per week:

| Column | Type | Meaning |
|---|---|---|
| sku_id | text | SKU001 to SKU033 |
| week_no | integer | 1 to 144, weeks start on Monday |
| week_start | text, YYYY-MM-DD | Monday of the week |
| is_festive_week | integer | 1 = festive, 0 = not festive |
| festival_label | text | festival name; blank (NaN) in a non-festive week |
| weekly_units | decimal | units sold in the week |
| price_inr | integer | fixed price in INR |

`data/sku_master.csv` has sku_id (text), sku_name (text), category (text) and launch_date (text, YYYY-MM-DD). Join the two files on sku_id.

Rules:

1. Baseline of a SKU for week W = mean weekly_units of its non-festive weeks among weeks W-12 to W-1.
2. A SKU qualifies for week W only if it has at least 4 such weeks. Leave it out of week W otherwise.
3. Festive ratio = weekly_units of festive week W divided by the baseline for W.
4. Multiplier of a (category, festival_label) pair = mean of the festive ratios over all qualifying SKUs of that category and all weeks with that label and week_no <= origin.

**Constraints**

- Use only the columns listed.
- Find non-festive weeks with is_festive_week = 0, not by comparing festival_label with an empty string.
- Use no row with week_no greater than origin.
- Average the SKU-level ratios. Do not divide category totals.
- List assumptions instead of guessing.

**Format**

1. The function, with a docstring and snake_case names.
2. Its output: a table with columns category, festival_label, multiplier (3 decimals).
3. A list of assumptions.
4. One check that proves no week after the origin was used.

## D3 Library entry

**Name:** Festival uplift by category

**Use When:** You need one festival week compared with its normal weeks, by category, from a weekly sales table.

**Inputs:** {weekly_table}, {sku_table}, {festival_label}, {festival_week_no}, {window_weeks}

**Prompt:**

> Task: Write one SQLite query that returns the {festival_label} uplift for each category.
> Context: {weekly_table} has sku_id, week_no, is_festive_week, festival_label and weekly_units, already cleaned. {sku_table} has sku_id and category. The festival week is week {festival_week_no}.
> Rules: Add weekly_units by category and week. Base = average of the category totals over the non-festive weeks (is_festive_week = 0) among the {window_weeks} weeks just before week {festival_week_no}. Uplift = festival week total divided by base.
> Constraints: Use only the columns listed. List assumptions instead of guessing.
> Format: category, festival_week_units, base_units, number of base weeks, uplift (2 decimals), sorted by category.

**Check Before Sending:**

- [ ] Festival week: does {festival_week_no} carry {festival_label} in the calendar? (Defect 1)
- [ ] Festive weeks: does the base keep only is_festive_week = 0, and does the count of base weeks prove it? (Defect 2)
- [ ] Window: does it run from {festival_week_no} minus {window_weeks} to {festival_week_no} minus 1? (Defect 3)
- [ ] IDs: does every sku_id in the sales table match one in {sku_table}, so the join drops no rows? (Defect 4)
- [ ] Entry errors: are there no daily values above 1,000? (Defect 5)
- [ ] Blanks: is weekly demand 7 x the daily average, so a blank day is not counted as 0? (Defect 6)
- [ ] Duplicates: have exact duplicate rows been removed? (Defect 7)

**Last Updated:** 25 December 2026
