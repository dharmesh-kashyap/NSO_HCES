
from pathlib import Path
import pandas as pd

# 1. Locate the original HCES file
source = Path(
    "data/raw/HCES/"
    "Household Consumption Expenditure Survey 2022-23/"
    "LEVEL - 02 (Section 3).csv"
)

# 2. Define the output location
output = Path(
    "data/bronze/hces_2022_23/level_02_sample.parquet"
)

# 3. Create the output folder
output.parent.mkdir(parents=True, exist_ok=True)

# 4. Read only 1,000 records
df = pd.read_csv(
    source,
    nrows=1000,
    dtype=str,
    keep_default_na=False
)

# 5. Save the sample as Parquet
df.to_parquet(
    output,
    engine="pyarrow",
    index=False
)

# 6. Display a summary
print("Source:", source.name)
print("Rows:", len(df))
print("Columns:", len(df.columns))
print("Output:", output)
print("Size (KB):", round(output.stat().st_size / 1024, 2))


check = pd.read_parquet(output)

assert len(check) == len(df)
assert list(check.columns) == list(df.columns)
assert check.equals(df)

print("Validation passed: Parquet matches the source sample.")