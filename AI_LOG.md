# E4 – Development & AI Assistance Log

## Project Contribution

**Primary Developer:** : Kush Agarwal.
**Enrollment Number:** :  (we_da_en_ii_2608362)
**Developer EmailId** : kushagarwal40@gmail.com

**AI Assistant:** Claude

I was responsible for the overall development, implementation, execution and testing of this project.

I independently set up the Python environment, configured VS Code, created the project structure and executed all Python scripts and SQL queries on my local machine.

Claude was used as a supporting AI assistant for technical guidance, suggestions, code reviews, debugging assistance and explanations of Python and SQL logic.

All scripts and SQL queries were executed and tested by me. I independently checked the generated outputs against the expected figures, verified intermediate results and validated the final deliverables.

## Development & Testing Activities

### A1 – Data Cleaning
- Implemented and tested `clean_data.py` based on the five specified cleaning rules.
- Executed the script locally and verified the output.
- Confirmed the row count changed from 30,374 to 30,324.
- Verified SKU IDs reduced from 96 to 33, 12 values were blanked and 254 blanks remained.
- Used Claude for suggestions and explanations of the cleaning logic.

### A2 – Weekly Demand SQL
- Implemented and executed the weekly demand SQL query.
- Ran the weekly demand SQL on my computer. It joins daily sales to the calendar by date and calculates weekly units as 7 × the average of the recorded daily units (blank days are skipped).
- Checked that SKU031 to SKU033 had four weeks each.
- Validated the 4,332 output rows and compared the results with pandas.
- Used Claude for SQL logic guidance and review.

### A3 – Data Quality Log
- Prepared the data-quality documentation.
- Verified the number of rows affected by each cleaning rule.
- Improved the wording and clarity of the explanations with Claude's suggestions.

### B1 – Forecasting Functions
- Implemented the baseline, multiplier and forecast functions.
- Executed validation checks to ensure future data was not used.
- Verified the forecast by removing all weeks after origin 94.
- Used Claude for guidance on forecast logic and validation.

### B2 – Forecast Execution
- Executed the forecast at origin 144.
- Validated the generated output locally.
- Confirmed 120 rows, 87,707 units and INR 34,970,763.
- Verified that week 147 corresponded to Diwali.

### B3 – SKU Ranking SQL
- Implemented and executed the ranking SQL query.
- Verified that the output contained 18 rows.
- Confirmed that three SKUs were selected for each of the six categories.

### C1 – Backtesting
- Implemented and executed `backtest.py` using the supplied APE helper.
- Verified the generated backtesting output.
- Confirmed that the output contained 360 rows.

### C2 – Forecast Accuracy
- Generated and validated the forecast accuracy tables.
- Checked the model performance against the baseline.
- Confirmed model MAPE of 8.81% and baseline MAPE of 16.22%.
- Used Claude for assistance in interpreting the accuracy metrics.

### C3 – Accuracy Band & Verdict
- Calculated the forecast accuracy band.
- Prepared the final model verdict.
- Verified that 96.7% of actual values were within the accuracy band.

### D1 – Multiplier Prompt
- Prepared the prompt for the multiplier calculation step.
- Reviewed the prompt against rules R2 to R4.
- Used Claude for suggestions and consistency checks.

### D2 – SQL Defect Identification & Fixes
- Executed and tested the supplied draft SQL.
- Identified and investigated seven defects.
- Ran individual proof queries to validate each defect.
- Applied the required corrections and executed the corrected SQL.
- Used Claude for debugging suggestions and review.

### D3 – Reusable Library Entry
- Prepared the reusable library documentation.
- Mapped each of the seven identified defects to a corresponding checklist item.
- Used Claude to review the completeness of the checklist.

### E1 – Decision Memo
- Prepared the decision memo using the validated project results.
- Cross-checked the figures against the generated CSV files.
- Ensured the document remained within the 300-word limit.
- Used Claude for drafting suggestions and wording improvements.

### E2 – Model Card
- Prepared the model card.
- Verified the figures against the C2 and C3 results.
- Ensured the document remained within the 350-word limit.
- Used Claude for explanations and documentation suggestions.

### E3 – Cold-Start Forecasting
- Implemented and executed the cold-start SQL and forecasting checks.
- Validated the results for three new SKUs.
- Confirmed two non-festive weeks per SKU and 12 forecast rows.
- Used Claude for guidance on the cold-start approach.

### E4 – AI Assistance Documentation
- Prepared and updated this development and AI assistance log.
- Documented the actual development, testing and validation activities.
- Used Claude to improve the structure and clarity of the documentation.

### E5 – Repository Validation
- Executed the complete project workflow from an empty data folder.
- Followed the required execution order.
- Verified that all steps completed successfully.
- Confirmed that the expected CSV files were generated.
- Used Claude for execution-order suggestions and repository review.

## Analysis Limitations

- The dataset is synthetic, so the results do not represent Zepto's actual sales.
- The dataset does not contain stock, promotion, price-change, weather or competitor information. Therefore, a low-sales day could be caused by a stock-out, but this cannot be established from the available data.
- Each festival has only two or three historical occurrences.
- The three new SKUs have only two non-festive weeks of historical data each.
- The reason for differences in festival uplift between SKUs remains unknown.

## Final Acknowledgement

The project implementation, local execution, testing and output validation were performed by me. Claude served as a supporting AI tool throughout the project, providing technical suggestions, explanations, code review and debugging assistance.

I reviewed and verified the generated results against the project requirements before considering the deliverables complete.
