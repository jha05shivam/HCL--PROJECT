# Problem Statement and KPI Definitions

## Problem statement

Employee attrition creates operational disruption and replacement costs. The purpose of this project is to examine the IBM HR Analytics Employee Attrition dataset, quantify attrition, compare patterns across employee groups, and communicate descriptive findings through a Power BI dashboard.

The project is descriptive. It does not establish why an employee left and must not be used to make individual employment decisions.

## Business questions

1. What proportion of employees in the dataset have `Attrition = Yes`?
2. How does attrition differ by department and job role?
3. How does attrition vary across tenure, age, and monthly-income bands?
4. Are there visible differences by gender, business travel, overtime, or job satisfaction?
5. Which patterns deserve further investigation by HR?

## KPI definitions

| KPI | Definition | Calculation |
|---|---|---|
| Total Employees | Number of employee records | Count of EmployeeNumber / rows |
| Employees Left | Records where Attrition = Yes | Count where Attrition = Yes |
| Active Employees | Records where Attrition = No | Count where Attrition = No |
| Attrition Rate | Share of records with Attrition = Yes | Employees Left / Total Employees |
| Average Tenure | Average YearsAtCompany | Mean of YearsAtCompany |
| Average Monthly Income | Average MonthlyIncome | Mean of MonthlyIncome |
| Average Age | Average Age | Mean of Age |

### Denominator and interpretation

The attrition rate in this project is calculated over all employee records in the supplied dataset:

`Attrition Rate = Employees Left / Total Employees`

This dataset is a snapshot and does not provide a full time-series workforce denominator. Do not label this as an annual attrition rate unless a valid period-based denominator is available.

### Segmentation

Calculate attrition rate separately within each segment:

`Segment Attrition Rate = Employees Left in Segment / Total Employees in Segment`

Do not confuse the percentage of all leavers belonging to a segment with the attrition rate within that segment.

## Scope

Included:
- Data inspection and quality checks
- Conservative cleaning
- Descriptive analysis in Python
- Oracle relational tables, queries, and views
- Power BI dashboard with slicers and drill-through

Not included:
- Predictive attrition model
- Causal inference
- Individual employee risk scoring
- Recommendations based on unverified assumptions
