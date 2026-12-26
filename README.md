# Swiggy_Catalouge_Capstone
restaurants_raw.csv rows = 1665
sum of monthly_orders = 538485
sum of price_for_two = 800700

## Run order

Run the following commands from the repository root using Python 3.9 or newer:

```bash
python -m pip install -r requirements.txt
python generate_data.py
python code/part_a.py
python code/part_b.py
python code/part_c.py
```

The generator creates the synthetic dataset in `data/`. Parts A, B and C regenerate the results files in `outputs/`.

## Data cleaning rules and justification

1. **Drop exact duplicates:** Removing repeated rows while keeping the first occurrence prevents the same record from being counted more than once.
2. **Count defects:** Counting data-quality issues after removing duplicates and before making corrections provides an accurate baseline of the problems in the deduplicated data.
3. **Standardize text:** Standardizing city names, cuisines and chain status ensures that equivalent values are grouped consistently during analysis.
4. **Replace impossible values:** Replacing impossible ratings, prices and order counts with the respective valid-value medians, calculated across all deduplicated rows before any replacement, reduces the influence of extreme values while retaining the records.
5. **Fill blank ratings:** Filling blank ratings with the mean of non-blank ratings, calculated after correcting impossible values and before filling blanks, retains records without allowing impossible ratings to distort the replacement value.
6. **Filter Tier 1 cities:** Keeping only the eight specified Tier 1 cities ensures that the analysis matches the project's geographical scope.
7. **Assign price tiers:** Categorizing restaurants using the cleaned price-for-two values allows consistent comparisons across Budget, Mid, Premium and Luxe segments.

## AI assistance

I used ChatGPT for step-by-step coding guidance, drafting, debugging and refactoring the Python scripts in Parts A, B and C. I also used it to review, organize and polish my findings and other written deliverables. I ran the scripts locally, checked the reported results against their outputs, and used those results to make and verify my recommendations. Part D records the baseline and guided AI responses and their verification.