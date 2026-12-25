# E4 - AI Usage Log

**Submitted by:** Kush Agarwal

**Email:** kushagarwal40@gmail.com

**Enrollment number:** we_da_en_ii_2608362

**Batch:** WE-DA-EN-II-2608

**AI Tool Used:** Claude

## How I Used AI

I worked on the project implementation myself. I wrote and updated the Python code and SQL queries, executed the scripts on my computer, checked the generated outputs, and tested the results against the project requirements.

I used Claude as an assistant whenever I needed help understanding an approach, exploring possible solutions, checking logic, interpreting errors, or reviewing results.

Claude provided suggestions and explanations, but I made the implementation decisions, applied the changes, and performed the actual execution and testing.

## My Contribution and AI Assistance

### A1 - Data Cleaning

I implemented the data-cleaning steps in `clean_data.py`, ran the script locally, and checked the row counts, SKU count, and blank values against the requirements.

Claude helped me understand the cleaning approaches and suggested checks for validating the five rules.

### A2 - Weekly Demand SQL

I prepared and executed the weekly-demand SQL query. I checked the generated CSV, including the weekly records for SKU031 to SKU033.

Claude helped explain the SQL join, aggregation, and `7 * AVG` calculation and suggested ways to cross-check the output.

### A3 - Data Quality Log

I prepared the data-quality log and verified the counts affected by each cleaning rule.

Claude suggested clearer wording and helped explain how missing `units_sold` values should be interpreted.

### B1 - Forecasting Logic

I implemented the baseline, festival-multiplier, and forecast logic. I also checked that the forecast used only data available at the selected origin.

Claude helped me understand the forecasting approach and suggested a data-leakage check using an earlier forecast origin.

### B2 - Forecast at Origin 144

I ran the forecast at origin 144 and checked the 120 output rows, total forecast units, INR value, and Diwali peak.

Claude helped me interpret the forecast output and suggested validation checks.

### B3 - SKU Ranking

I prepared and executed the ranking SQL query. I verified that it returned three SKUs for each of the six categories.

Claude helped review the ranking logic and explain the query.

### C1 - Backtesting

I implemented and executed the backtesting script. I checked that the generated output contained 360 rows.

Claude explained the backtesting logic and the supplied APE calculation.

### C2 - Accuracy Analysis

I calculated and checked the accuracy results, including the model MAPE and the no-uplift comparison.

Claude helped me understand the accuracy metrics and suggested ways to present the comparison.

### C3 - Accuracy Band

I calculated the error statistics and forecast band, then checked the percentage of actual values falling inside the band.

Claude explained the statistical interpretation and helped review the assumptions behind the band.

### D1 - Prompt for Festival Multiplier

I prepared the prompt for the festival-multiplier step and checked that it reflected the project rules.

Claude suggested improvements to the prompt and helped compare it with rules R2 to R4.

### D2 - Draft Audit

I reviewed the supplied draft query, identified the issues, applied corrections, and ran checks for the identified defects.

Claude helped explain possible defects and suggested proof queries and corrections.

### D3 - Reusable Prompt Library

I prepared the reusable prompt-library entry based on the issues identified in D2.

Claude suggested a checklist structure linking the checks to the defects.

### E1 - Decision Memo

I prepared and reviewed the decision memo, checking that its figures agreed with the project outputs and that it met the word limit.

Claude suggested ways to structure the memo and helped review clarity and consistency.

### E2 - Model Card

I prepared the model card and checked its metrics and limitations against the backtest results.

Claude helped explain the model-card sections and suggested concise wording.

### E3 - Cold-Start Forecast

I implemented and executed the cold-start forecast and validation checks. I then checked the three new SKUs and the 12 forecast rows.

Claude helped discuss the cold-start approach, validation checks, and interpretation of the limited history.

### E4 - AI Usage Log

I prepared this AI usage log and reviewed it to ensure it accurately describes my contribution and Claude's assistance.

Claude helped organize the log and improve its wording.

### E5 - Repository and Execution

I set up the repository run order, executed the project steps locally, and checked that the expected output files were generated.

Claude suggested a clear execution sequence and a final repository checklist.

## Testing and Verification Performed by Me

I ran the project scripts and SQL queries on my own computer and checked the generated outputs.

The main checks I performed included:

- Cleaning output: 30,374 rows reduced to 30,324.
- Distinct SKU IDs reduced from 96 to 33.
- 12 high values were set to blank.
- Final blank count was 254.
- Weekly demand output contained 4,332 rows, including four weeks each for the three new SKUs.
- Main forecast at origin 144 contained 120 rows.
- Total forecast was 87,707 units and INR 34,970,763.
- Backtest output contained 360 rows.
- Model MAPE was 8.81%, compared with 16.22% for the no-uplift forecast.
- 96.7% of backtest actuals fell inside the calculated forecast band.
- Cold-start forecast contained 12 rows covering three new SKUs.

These are checks I performed on the project outputs. Claude's suggestions were used as support. I reviewed the results and remained responsible for the final implementation and validation.

## Analysis Limits

- The data is synthetic, so the results say nothing about Zepto's real sales.
- The data has no stock, promotion, price-change, weather, or competitor columns. A low-sales day could be a stock-out, and the data cannot show it.
- Each festival has only two or three past occurrences.
- The three new SKUs have only two non-festive weeks each.
- The reason festival uplift differs between SKUs is unknown.
