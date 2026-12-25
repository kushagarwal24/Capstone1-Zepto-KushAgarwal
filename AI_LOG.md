E4 AI log
Submitted by: Kush Agarwal

Enrollment number: we_da_en_ii_2608362

Batch: WE-DA-EN-II-2608

AI tool used: Claude (for suggestions, explanations, and review support during the project).
How I used AI
I worked on the project implementation myself. I wrote and updated the Python code and SQL queries, executed the scripts on my computer, checked the generated outputs, and tested the results against the project requirements.

I used Claude as an assistant when I needed help understanding an approach, exploring possible solutions, checking logic, interpreting errors, or reviewing results. Claude provided suggestions and explanations, but I made the implementation decisions, applied the changes, and performed the actual execution and testing.
Task-wise contribution
Task	My work: implementation and testing	How Claude helped
A1	Implemented the data-cleaning steps in clean_data.py, ran the script locally, and checked the row counts, SKU count, and blank values against the requirements.	Explained cleaning approaches and suggested checks for validating the five rules.
A2	Prepared and ran the weekly-demand SQL, then checked the generated CSV, including the weekly records for SKU031 to SKU033.	Helped explain the SQL join, aggregation, and the 7 * AVG calculation; suggested ways to cross-check the output.
A3	Prepared the data-quality log and verified the counts affected by each cleaning rule.	Suggested clearer wording and helped explain how missing units_sold values should be interpreted.
B1	Implemented the baseline, festival-multiplier, and forecast logic, and checked that the forecast used only data available at the selected origin.	Discussed the forecasting approach and suggested a data-leakage check using an earlier forecast origin.
B2	Ran the forecast at origin 144 and checked the 120 output rows, total forecast units, INR value, and Diwali peak.	Helped interpret the forecast output and suggested validation checks.
B3	Prepared and ran the ranking SQL, then checked that it returned three SKUs for each of the six categories.	Helped review the ranking logic and explain the query.
C1	Implemented and ran the backtest, then checked that the output contained 360 rows.	Explained the backtesting logic and the supplied APE calculation.
C2	Calculated and checked the accuracy results, including the model MAPE and the no-uplift comparison.	Helped interpret the accuracy metrics and suggested ways to present the comparison.
C3	Calculated the error statistics and forecast band, then checked the percentage of actual values falling inside the band.	Explained the statistical interpretation and helped review the assumptions behind the band.
D1	Prepared the prompt for the festival-multiplier step and checked that it reflected the project rules.	Suggested improvements to the prompt and helped compare it with rules R2 to R4.
D2	Reviewed the supplied draft query, identified the issues, applied corrections, and ran checks for the identified defects.	Helped explain possible defects and suggested proof queries and corrections.
D3	Prepared the reusable prompt-library entry based on the issues identified in D2.	Suggested a checklist structure linking the checks to the defects.
E1	Prepared and reviewed the decision memo, checking that its figures agreed with the project outputs and that it met the word limit.	Suggested ways to structure the memo and helped review clarity and consistency.
E2	Prepared the model card and checked its metrics and limitations against the backtest results.	Helped explain the model-card sections and suggested concise wording.
E3	Implemented and ran the cold-start forecast and validation checks, then checked the three new SKUs and the 12 forecast rows.	Helped discuss the cold-start approach, the validation checks, and how to interpret the limited history.
E4	Prepared this AI usage log and reviewed it to ensure it describes my contribution and Claude's assistance accurately.	Helped organize the log and improve its wording.
E5	Set up the repository run order, executed the project steps locally, and checked that the expected output files were generated.	Suggested a clear execution sequence and a final repository checklist.
Testing and verification performed by me
I ran the project scripts and SQL queries on my own computer and checked the generated outputs. The main checks included:
- Cleaning output: 30,374 rows reduced to 30,324; distinct SKU IDs reduced from 96 to 33; 12 high values were set to blank; final blank count was 254.
- Weekly demand output: 4,332 rows, including four weeks each for the three new SKUs.
- Main forecast at origin 144: 120 rows, 87,707 forecast units, and INR 34,970,763 total forecast value.
- Backtest: 360 rows; model MAPE of 8.81% compared with 16.22% for the no-uplift forecast.
- Forecast band: 96.7% of backtest actuals fell inside the calculated band.
- Cold-start forecast: 12 rows covering three new SKUs.
These are checks I performed on the project outputs. Claude's suggestions were used as support; I reviewed the results and remained responsible for the final implementation and validation.
Analysis limits
- The data is synthetic, so the results say nothing about Zepto's real sales.
- The data has no stock, promotion, price-change, weather, or competitor columns. A low-sales day could be a stock-out, and the data cannot show it.
- Each festival has only two or three past occurrences.
- The three new SKUs have only two non-festive weeks each.
- The reason festival uplift differs between SKUs is unknown.

## Final Acknowledgement

The project implementation, local execution, testing and output validation were performed by me. Claude served as a supporting AI tool throughout the project, providing technical suggestions, explanations, code review and debugging assistance.

I reviewed and verified the generated results against the project requirements before considering the deliverables complete.
