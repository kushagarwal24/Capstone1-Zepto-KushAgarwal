# **Zepto - SKU-Level Demand-Forecasting Model**

**Primary Developer:** : Kush Agarwal.
**Enrollment Number:** :  (we_da_en_ii_2608362)
**Developer EmailId** : kushagarwal40@gmail.com

A 4-week demand forecast (weeks 145 to 148, 6 Oct to 2 Nov 2025) for 33 SKUs in one Mumbai dark-store cluster. All sales data is synthetic. Money is in INR.

## **Run order**

Run from the repository root with Python 3, pandas and NumPy.

```
pip install pandas numpy
python generate_data.py
python clean_data.py
python run_sql.py sql/01_weekly_demand.sql data/weekly_demand.csv
python forecast.py
python backtest.py
python run_sql.py sql/02_rank_forecast.sql
python run_sql.py sql/03_cold_start.sql
```

Run `backtest.py` after every run of `forecast.py`, because it adds `lower_units` and `upper_units` to `outputs/forecast_next4w.csv`. `forecast.py` also writes the E3 file `outputs/forecast_cold_start.csv`.

## **Task reference**

- A1 to A3, B2, B3, C1 to C3, E2, E3: This file
- D1, D3: `ai/prompt_library.md`
- D2: `ai/draft_audit.md`
- E1: `docs/decision_memo.md`
- E4: `AI_LOG.md`

## **A1 Cleaning output**

```plaintext
Rule 1: drop exact duplicate rows
  rows              : 30374 -> 30324
  distinct sku_id   : 96 -> 96
  blank units_sold  : 242 -> 242

Rule 2: strip spaces and uppercase sku_id
  rows              : 30324 -> 30324
  distinct sku_id   : 96 -> 33
  blank units_sold  : 242 -> 242

Rule 3: selling_price text to price_inr
  rows              : 30324 -> 30324
  distinct sku_id   : 33 -> 33
  blank units_sold  : 242 -> 242

Rule 4: blank units_sold above 1,000
  rows              : 30324 -> 30324
  distinct sku_id   : 33 -> 33
  blank units_sold  : 242 -> 254

Rule 5: keep other blanks as blank
  rows              : 30324 -> 30324
  distinct sku_id   : 33 -> 33
  blank units_sold  : 254 -> 254

Saved data/clean_daily_sales.csv with 30324 rows
```

## **A2 Weekly demand table**

`data/weekly_demand.csv` has 4,332 rows:

- 30 core SKUs × 144 weeks = 4,320 rows
- 3 new SKUs × 4 weeks = 12 rows

## **A3 Data-quality log**

**Rule 1: Drop exact duplicate rows**

- Rows affected: 50 rows removed.
- Check: Rows reduced from 30,374 to 30,324.

**Rule 2: Strip spaces and uppercase sku_id**

- Rows affected: 2,143 rows changed.
- Check: Distinct `sku_id` reduced from 96 to 33, matching the number of SKUs in `sku_master.csv`.

**Rule 3: Convert selling_price text to price_inr**

- Rows affected: 24,188 rows had `"Rs. "` or the rupee sign removed; all 30,324 rows converted.
- Check: `price_inr` is a whole-number column with no blanks, and each SKU has exactly one price.

**Rule 4: Blank units_sold above 1,000**

- Rows affected: 12 values set to blank.
- Check: Blank count increased from 242 to 254; the largest remaining value is 384.

**Rule 5: Keep other blanks as blank**

- Rows affected: 0 rows changed (242 blanks kept).
- Check: Blank count stays at 254.

### **Blank units_sold: three questions**

**Do I need this column?**

Yes. The whole forecast depends on units sold, so I cannot drop it.

**What does a blank mean?**

The sale was not recorded that day (242 values), or the number was a typing error that rule 4 removed (12 values). It does not mean zero sales.

**Would filling it invent information?**

Yes. If I put 0, I would be saying nobody bought the product that day, and the data does not say that.

Example: SKU001 has one blank day in week 9. Using the six recorded days gives 144.67 units for the week. With a 0 it would drop to 124, and we would order too little.

## **B2 Forecast at origin 144**

```plaintext
B2: saved outputs/forecast_next4w.csv with 120 rows

B2: cluster total per forecast week

 week_no  festival_label  forecast_units  value_inr
 145      NaN             17604           6908891
 146      Diwali run-up   23751           9592995
 147      Diwali          29852          12222899
 148      Post-Diwali     16501           6245979

B2: 4-week total: 87707 units, INR 34970763

B2: cold-start SKUs left out: SKU031, SKU032, SKU033
```

Week 147 (Diwali) is the peak in both units and INR. SKU031, SKU032 and SKU033 are left out because each has fewer than 4 non-festive weeks.

## **B3 Top 3 SKUs of each category by 4-week value**

**Beverages**

1. SKU025 - Rose Sharbat 750ml - INR 1,009,205 - 30.5%
2. SKU024 - Coconut Water 200ml - INR 860,389 - 26.0%
3. SKU022 - Filter Coffee 250g - INR 760,681 - 23.0%

**Diyas & Decor**

1. SKU012 - Rangoli Colour Set - INR 1,070,670 - 37.1%
2. SKU011 - Clay Diya Pack of 12 - INR 878,183 - 30.4%
3. SKU015 - Torana Door Hanging - INR 363,876 - 12.6%

**Dry Fruits**

1. SKU006 - Almonds 500g - INR 1,938,768 - 24.5%
2. SKU007 - Cashews 500g - INR 1,894,293 - 23.9%
3. SKU008 - Raisins 500g - INR 1,609,152 - 20.3%

**Snacks**

1. SKU016 - Namkeen Mix 400g - INR 1,119,986 - 36.6%
2. SKU020 - Masala Peanuts 200g - INR 591,581 - 19.4%
3. SKU018 - Chakli 250g - INR 475,725 - 15.6%

**Staples**

1. SKU029 - Sugar 1kg - INR 3,449,487 - 28.4%
2. SKU026 - Sunflower Oil 1L - INR 2,982,038 - 24.6%
3. SKU030 - Ghee 500ml - INR 2,794,611 - 23.0%

**Sweets**

1. SKU005 - Rasgulla Tin 1kg - INR 1,582,579 - 27.9%
2. SKU004 - Motichoor Ladoo 500g - INR 1,273,620 - 22.5%
3. SKU002 - Soan Papdi 500g - INR 1,254,076 - 22.1%

## **C1 to C3 Backtest output**

```plaintext
C1: saved outputs/backtest.csv with 360 rows

C2: MAPE overall (%)
ape_model         8.81
ape_no_uplift    16.22

C2: MAPE by is_festive_week (%)

                 ape_model  ape_no_uplift  rows
is_festive_week
0                     7.69           7.69   210
1                    10.39          28.17   150

C2: MAPE by category (%)

               ape_model  ape_no_uplift  rows
category
Beverages           7.93          11.05    60
Diyas & Decor      10.07          20.11    60
Dry Fruits         10.10          18.59    60
Snacks              8.70          16.27    60
Staples             8.17           9.21    60
Sweets              7.92          22.10    60

C2: MAPE by origin (%)

        ape_model  ape_no_uplift  rows
origin
94           9.70          25.55   120
113          8.61          12.14   120
134          8.13          10.98   120

C3: mu = 0.0192, s = 0.1115

C3: band = forecast x 0.8007 to forecast x 1.2377

C3: within 1 s = 66.9% (rule 68%)
C3: within 2 s = 96.9% (rule 95%)

C3: backtest actuals inside the band = 96.7%

C3: 4-week band = 70225 to 108558 units,
INR 28000126 to INR 43284519
```

## **C2 Accuracy tables**

**Overall accuracy**

- Rows: 360
- MAPE, model: 8.81%
- MAPE, no uplift: 16.22%

**Festive versus non-festive**

- Festive weeks: 150 rows, model MAPE 10.39%, no-uplift MAPE 28.17%.
- Non-festive weeks: 210 rows, model MAPE 7.69%, no-uplift MAPE 7.69%.

**Overall:** The model's average error is about half that of the no-uplift forecast.

**Festive versus non-festive:** All of the gain comes from festive weeks; in other weeks the multiplier is 1, so the two forecasts are the same.

**Accuracy by category**

- Beverages: 60 rows, model MAPE 7.93%, no-uplift MAPE 11.05%.
- Diyas & Decor: 60 rows, model MAPE 10.07%, no-uplift MAPE 20.11%.
- Dry Fruits: 60 rows, model MAPE 10.10%, no-uplift MAPE 18.59%.
- Snacks: 60 rows, model MAPE 8.70%, no-uplift MAPE 16.27%.
- Staples: 60 rows, model MAPE 8.17%, no-uplift MAPE 9.21%.
- Sweets: 60 rows, model MAPE 7.92%, no-uplift MAPE 22.10%.

**By category:** The model is better in all six categories; Sweets gains the most and Staples the least, against the no-uplift forecast.

## **C3 Accuracy band**

- Mean of e (mu): 0.0192 (benchmark: 0 = no bias)
- Standard deviation of e (s): 0.1115
- Share within mu +/- 1 s: 66.9% (benchmark: 68%)
- Share within mu +/- 2 s: 96.9% (benchmark: 95%)
- Backtest actuals inside the band: 96.7% (benchmark: 95%)

**Verdict:** The errors follow the empirical rule closely, so the band (forecast × 0.8007 to forecast × 1.2377) is usable for ordering, although it was tested on the same 360 rows that set it.

The 4-week totals of the band add up the edges of every SKU and week.

**Assumption:** All SKUs miss in the same direction together, so the total band is likely wider than needed.

## **E2 Model card**

**What is forecast**

Weekly units and INR value for 30 SKUs in one Mumbai dark-store cluster, for weeks 145 to 148 (6 October to 2 November 2025). Three new SKUs are forecast separately (E3).

**Data**

Synthetic daily sales for 144 weeks, 2 January 2023 to 5 October 2025, cleaned in Part A.

**Method**

1. Weekly units = 7 × the average of the recorded days.
2. Baseline = mean of the non-festive weeks among the last 12.
3. Festive ratio = festive week units divided by that week's baseline.
4. Multiplier = mean ratio per category and festival, up to the origin.
5. Forecast = baseline × multiplier (× 1 in a normal week).

**Accuracy bounds**

Backtest MAPE is 8.81% overall, 10.39% in festive weeks and 7.69% in non-festive weeks; without uplift it is 16.22% overall.

The relative error has mean 0.0192 and standard deviation 0.1115.

The band is forecast × 0.8007 to forecast × 1.2377 and held 96.7% of backtest actuals.

**Drift risks**

- **Accuracy gets worse:** Average APE of the latest 4 weeks. Re-fit when above 13.2% (1.5 × 8.81%).
- **Demand grows past the baseline:** Average relative error of the latest 4 weeks. Re-fit when above +0.10 or below -0.10.
- **Festival response changes:** Actual festive ratio of a category against its multiplier. Re-fit when it differs by more than 20%.

The thresholds are an **Assumption**, to be reviewed after each festival.

**Limitations**

1. The data is synthetic, so the accuracy may not hold for real sales.
2. Each festival has only two or three past occurrences, so a multiplier rests on few events.
3. The baseline is a flat average, so it does not project growth. The data also has no stock, price-change or promotion columns, so their effect is unknown.

## **E3 Cold-start extension**

### **(a) SKUs with fewer than 4 non-festive weeks in weeks 133 to 144**

```plaintext
sku_id   sku_name                  launch_date  non_festive_weeks
SKU031   Dark Chocolate Gift Box   2025-09-08   2
SKU032   Sugar-Free Mithai Box     2025-09-08   2
SKU033   Eco Clay Diya Set         2025-09-08   2
```

### **(b) to (d) Output**

```plaintext
E3 (b): saved outputs/forecast_cold_start.csv with 12 rows

sku_id  week_no festival_label  n_weeks  baseline_units  multiplier  forecast_units  price_inr  value_inr

SKU031  145     NaN             2        613.0           1.00        613.00          625        383125.00
SKU031  146     Diwali run-up   2        613.0           1.64        1002.43         625        626517.19
SKU031  147     Diwali          2        613.0           2.45        1499.44         625        937148.35
SKU031  148     Post-Diwali     2        613.0           0.71        434.91          625        271820.20

SKU032  145     NaN             2        505.5           1.00        505.50          480        242640.00
SKU032  146     Diwali run-up   2        505.5           1.64        826.63          480        396784.68
SKU032  147     Diwali          2        505.5           2.45        1236.49         480        593513.02
SKU032  148     Post-Diwali     2        505.5           0.71        358.64          480        172148.65

SKU033  145     NaN             2        304.5           1.00        304.50          185        56332.50
SKU033  146     Diwali run-up   2        304.5           2.37        720.90          185        133367.11
SKU033  147     Diwali          2        304.5           3.35        1020.02         185        188704.24
SKU033  148     Post-Diwali     2        304.5           0.74        225.22          185        41665.35

E3 (b): cold-start total: 8748 units, INR 4043766
```

### **E3 (c): Navratri reality check**

```plaintext
sku_id  week_no  baseline_units  multiplier  predicted  weekly_units  ape

SKU031  143      613.0           1.25        764.78     886.0         13.68
SKU031  144      613.0           1.25        764.78     718.0          6.51

SKU032  143      505.5           1.25        630.66     804.0         21.56
SKU032  144      505.5           1.25        630.66     791.0         20.27

SKU033  143      304.5           1.11        337.40     409.0         17.51
SKU033  144      304.5           1.11        337.40     370.0          8.81

E3 (c): mean ape 14.72%
```

### **E3 (d): Baseline intervals**

```plaintext
sku_id  n_weeks  baseline_units  sd     lower   upper

SKU031  2        613.0           59.40  530.68  695.32
SKU032  2        505.5           84.15  388.88  622.12
SKU033  2        304.5           43.13  244.72  364.28
```

**(c) Reading the check**

The mean APE is 14.72%, and 5 of the 6 actuals were above the prediction.

The multipliers already include weeks 143 and 144 for the 30 main SKUs, so this is not a fully independent test and the true error may be larger.

**(d) How far to trust these forecasts**

Trust these three forecasts less than the 30 main SKUs.

Their sample size is n = 2 non-festive weeks each, while a main SKU needs at least 4. Their Navratri error was 14.72%, against 10.39% for main SKUs in festive weeks.

With n = 2, a t-multiplier (12.71 rather than 1.96) would make each interval about 6.5 times wider, so these intervals are optimistic.

Order in small lots and update the baseline weekly.