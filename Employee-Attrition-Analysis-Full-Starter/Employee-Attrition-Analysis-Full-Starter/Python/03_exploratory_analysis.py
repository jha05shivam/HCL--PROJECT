import pandas as pd
import matplotlib.pyplot as plt
from config import PROCESSED_DIR, REPORTS_DIR

INPUT = PROCESSED_DIR / "cleaned_employee_attrition.csv"
if not INPUT.exists():
    raise FileNotFoundError("Run Python/02_data_cleaning.py first.")

df = pd.read_csv(INPUT)

required = ["Attrition", "Department", "YearsAtCompany", "MonthlyIncome", "Age"]
missing = [c for c in required if c not in df.columns]
if missing:
    raise ValueError(f"Missing required columns: {missing}")

total = len(df)
left = int((df["Attrition"] == "Yes").sum())
stayed = int((df["Attrition"] == "No").sum())
rate = left / total if total else 0

kpis = pd.DataFrame({
    "metric": ["Total Employees", "Employees Left", "Active Employees", "Attrition Rate"],
    "value": [total, left, stayed, rate]
})
kpis.to_csv(REPORTS_DIR / "overall_kpis.csv", index=False)

def grouped_attrition(column):
    result = (
        df.groupby(column, dropna=False)
          .agg(total_employees=("Attrition", "size"),
               employees_left=("Attrition", lambda s: (s == "Yes").sum()))
          .reset_index()
    )
    result["attrition_rate"] = (
        result["employees_left"] / result["total_employees"].replace(0, pd.NA)
    )
    return result

for col in ["Department", "Gender", "JobRole", "BusinessTravel", "OverTime"]:
    if col in df.columns:
        grouped_attrition(col).to_csv(REPORTS_DIR / f"attrition_by_{col.lower()}.csv", index=False)

# Tenure bands are descriptive groupings, not causal explanations.
df["TenureBand"] = pd.cut(
    df["YearsAtCompany"],
    bins=[-1, 1, 3, 5, 10, float("inf")],
    labels=["0-1", "2-3", "4-5", "6-10", "10+"]
)
grouped_attrition("TenureBand").to_csv(REPORTS_DIR / "attrition_by_tenure_band.csv", index=False)

df["IncomeBand"] = pd.qcut(
    df["MonthlyIncome"], q=4, duplicates="drop"
)
grouped_attrition("IncomeBand").to_csv(REPORTS_DIR / "attrition_by_income_band.csv", index=False)

# Plot attrition rate by department.
dept = grouped_attrition("Department").dropna(subset=["Department"])
plt.figure(figsize=(8, 5))
plt.bar(dept["Department"].astype(str), dept["attrition_rate"])
plt.title("Attrition Rate by Department")
plt.xlabel("Department")
plt.ylabel("Attrition rate")
plt.ylim(0, max(0.05, float(dept["attrition_rate"].max()) * 1.15))
plt.tight_layout()
plt.savefig(REPORTS_DIR / "attrition_by_department.png", dpi=160)
plt.close()

# Plot attrition counts by tenure band.
tenure = grouped_attrition("TenureBand").dropna(subset=["TenureBand"])
plt.figure(figsize=(8, 5))
plt.bar(tenure["TenureBand"].astype(str), tenure["employees_left"])
plt.title("Employees Left by Tenure Band")
plt.xlabel("Years at company")
plt.ylabel("Employees left")
plt.tight_layout()
plt.savefig(REPORTS_DIR / "employees_left_by_tenure.png", dpi=160)
plt.close()

print("Overall KPIs")
print(kpis.to_string(index=False))
print(f"\nOverall attrition rate: {rate:.2%}")
print(f"Reports and charts saved to: {REPORTS_DIR}")
