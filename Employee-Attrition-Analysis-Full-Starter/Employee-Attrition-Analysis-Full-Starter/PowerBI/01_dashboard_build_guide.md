# Power BI Dashboard Build Guide

## 1. Load data

- Open Power BI Desktop.
- Get Data -> Text/CSV.
- Select `Dataset/processed/cleaned_employee_attrition.csv`.
- In Power Query, confirm numeric columns are numeric and categorical columns are text.
- Select Close & Apply.

## 2. Create measures

Open `02_DAX_measures.dax` and create each measure in the model. The table name used below is `cleaned_employee_attrition`; rename references if Power BI gives the table a different name.

## 3. Suggested report layout

### Page 1: HR Attrition Overview
- KPI cards: Total Employees, Employees Left, Active Employees, Attrition Rate
- Clustered bar chart: Attrition Rate by Department
- Bar chart: Employees Left by Job Role
- Donut chart: Attrition Yes vs No (show count, not only percentage)
- Slicers: Department, Gender, BusinessTravel, OverTime

### Page 2: Workforce Segments
- Attrition Rate by TenureBand
- Attrition Rate by IncomeBand
- Attrition Rate by AgeBand
- Matrix: Department x JobRole with Total Employees, Employees Left, Attrition Rate
- Slicers: Department, Gender

### Drill-through
1. Add a new page named `Department Detail`.
2. Add `Department` to the Drill-through filters well.
3. Add KPI cards and charts for JobRole, Gender, OverTime, and TenureBand.
4. Right-click a department in a source visual -> Drill through -> Department Detail.
5. Add a Back button.

## 4. Formatting and validation

- Format Attrition Rate as Percentage.
- Use consistent titles and labels.
- Do not use 3D charts.
- Confirm totals match `Reports/generated/overall_kpis.csv`.
- Confirm department and tenure attrition rates match the Python CSV outputs.
- Test every slicer and drill-through interaction.
- Save as `Employee_Attrition_Dashboard.pbix` in this folder.

## 5. What to include in screenshots

Capture the overview page, segment page, slicers in use, and department drill-through page for the README.
