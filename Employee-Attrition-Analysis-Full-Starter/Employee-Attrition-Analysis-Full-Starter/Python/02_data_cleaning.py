import pandas as pd
from config import INPUT_FILE, PROCESSED_DIR, REPORTS_DIR

if not INPUT_FILE.exists():
    raise FileNotFoundError(
        f"Dataset not found: {INPUT_FILE}\n"
        "Download the IBM HR Attrition CSV and place it in Dataset/."
    )

df = pd.read_csv(INPUT_FILE)
rows_before = len(df)

# Remove only exact duplicate rows. Do not remove employees based on arbitrary rules.
df = df.drop_duplicates().copy()

# Trim whitespace in text columns without changing substantive values.
text_cols = df.select_dtypes(include=["object"]).columns
for col in text_cols:
    df[col] = df[col].astype("string").str.strip()

# Standard dataset validation.
required = {"EmployeeNumber", "Attrition", "Department", "YearsAtCompany", "MonthlyIncome"}
missing_columns = required - set(df.columns)
if missing_columns:
    raise ValueError(f"Expected columns are missing: {sorted(missing_columns)}")

# Preserve missing values; do not silently impute HR attributes.
df["EmployeeNumber"] = pd.to_numeric(df["EmployeeNumber"], errors="coerce")
df["YearsAtCompany"] = pd.to_numeric(df["YearsAtCompany"], errors="coerce")
df["MonthlyIncome"] = pd.to_numeric(df["MonthlyIncome"], errors="coerce")
df["Age"] = pd.to_numeric(df["Age"], errors="coerce")

# Basic domain checks: report invalid values rather than silently changing them.
invalid_attrition = sorted(set(df["Attrition"].dropna().unique()) - {"Yes", "No"})
if invalid_attrition:
    print("WARNING: unexpected Attrition values:", invalid_attrition)

output = PROCESSED_DIR / "cleaned_employee_attrition.csv"
df.to_csv(output, index=False)

quality = pd.DataFrame({
    "check": [
        "rows_before_cleaning",
        "rows_after_cleaning",
        "exact_duplicate_rows_removed",
        "missing_cells_after_cleaning",
        "duplicate_employee_numbers"
    ],
    "result": [
        rows_before,
        len(df),
        rows_before - len(df),
        int(df.isna().sum().sum()),
        int(df["EmployeeNumber"].duplicated().sum())
    ]
})
quality.to_csv(REPORTS_DIR / "cleaning_summary.csv", index=False)

print(f"Rows before: {rows_before}")
print(f"Rows after:  {len(df)}")
print(f"Removed exact duplicate rows: {rows_before - len(df)}")
print(f"Missing cells retained: {int(df.isna().sum().sum())}")
print(f"Saved cleaned file: {output}")
