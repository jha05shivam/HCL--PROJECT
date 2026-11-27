import pandas as pd
from config import INPUT_FILE, REPORTS_DIR

if not INPUT_FILE.exists():
    raise FileNotFoundError(
        f"Dataset not found: {INPUT_FILE}\n"
        "Download the IBM HR Attrition CSV and place it in Dataset/."
    )

df = pd.read_csv(INPUT_FILE)

print("\n--- DATASET SHAPE ---")
print(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")

print("\n--- FIRST FIVE ROWS ---")
print(df.head().to_string())

print("\n--- COLUMN TYPES ---")
print(df.dtypes.to_string())

print("\n--- MISSING VALUES ---")
missing = df.isna().sum().sort_values(ascending=False)
print(missing.to_string())

print("\n--- EXACT DUPLICATE ROWS ---")
print(int(df.duplicated().sum()))

print("\n--- ATTRITION COUNTS ---")
if "Attrition" in df.columns:
    print(df["Attrition"].value_counts(dropna=False).to_string())
else:
    print("Attrition column is missing.")

missing.rename("missing_count").to_csv(REPORTS_DIR / "missing_values.csv")
print(f"\nSaved missing-value summary to {REPORTS_DIR}")
