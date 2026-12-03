# Run report · 03 Dec 2026, 16:25

- Read 10,310 rows and 18 columns from `ObesityDataSet_raw_and_data_sinthetic.csv`.
- Fixed 1,499 inconsistent values ('Nope' → 'no', 'male' → 'Male', 'Motorbike' → 'Bike').
- Filled 286 missing `CAEC` values with the most common answer, 'Sometimes'.
- Filled 240 missing `MTRANS` values with the most common answer, 'Public_Transportation'.
- Filled 32 missing `FCVC` values with the median.
- Filled 123 missing `CH2O` values with the median.
- Turned decimal ratings (vegetables, meals, water, exercise, screen time) into whole-number levels.
- Removed 7,860 repeated rows (same answers, different id). 2,450 unique people left.
- All checks passed: only allowed values, no missing data, unique ids, sensible ages.
- Loaded 2,450 rows into table `obesity_data` in `fitness.db`.

## Health condition in the clean table

| condition | people |
|---|---:|
| Underweight | 386 |
| Healthy | 317 |
| Overweight | 776 |
| Obese | 661 |
| Severely Obese | 310 |
