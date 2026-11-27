# Employee Attrition Analysis

A beginner-friendly end-to-end analytics project using Python, Oracle SQL, and Power BI.

## Project status and honest limitations

This ZIP contains the complete project structure, starter code, SQL scripts, documentation, dashboard specification, DAX measures, and demo script.

It does **not** contain:
- The IBM HR dataset. Download it yourself (instructions below).
- A finished `.pbix` file. A genuine Power BI report must be built and saved in Power BI Desktop.
- A published GitHub repository or recorded demo video. Those require your accounts and actions.
- Verified analysis findings. The insights report is generated from your actual dataset after you run the analysis.

Do not present the starter files as completed outputs. Run and validate them first.

## Dataset

Use the IBM HR Analytics Employee Attrition dataset:
https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset

Download the CSV and place it here:

`Dataset/WA_Fn-UseC_-HR-Employee-Attrition.csv`

The scripts expect the standard IBM HR attrition dataset with columns such as `Attrition`, `Department`, `JobRole`, `MonthlyIncome`, `YearsAtCompany`, and `EmployeeNumber`.

## Recommended setup (Windows / VS Code)

1. Extract this ZIP.
2. Open the extracted `Employee-Attrition-Analysis-Full-Starter` folder in VS Code.
3. Install Python 3.10+.
4. Open a terminal in the project root and run:

```bash
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r Python/requirements.txt
```

5. Download the CSV into `Dataset/` using the exact filename above.
6. Run:

```bash
python Python/01_inspect_data.py
python Python/02_clean_data.py
python Python/03_exploratory_analysis.py
```

Generated files are written to `Dataset/processed/` and `Reports/generated/`.

## Oracle SQL

The SQL scripts target Oracle Database 19c or later. The recommended import method is SQL*Loader:
1. Create the staging table with `Oracle_SQL/01_create_tables.sql`.
2. Update the CSV path in `Oracle_SQL/load_employee_attrition.ctl`.
3. Run SQL*Loader using the control file (see `Oracle_SQL/02_load_data.md`).
4. Run `Oracle_SQL/03_analysis_queries.sql` and `Oracle_SQL/04_create_views.sql`.

The SQL scripts are provided but must be tested against your Oracle installation and local CSV path.

## Power BI

Follow `PowerBI/01_dashboard_build_guide.md`. Import `Dataset/processed/cleaned_employee_attrition.csv`, create measures from `PowerBI/02_DAX_measures.dax`, and build the report.

Save your actual report as:

`PowerBI/Employee_Attrition_Dashboard.pbix`

The `.pbix` is intentionally not faked or represented by an empty placeholder.

## Deliverables checklist

- [x] Problem statement and KPI definitions
- [x] Star-schema proposal and diagram source
- [x] Python inspection, cleaning, and EDA scripts
- [x] Oracle DDL, SQL*Loader control file, queries, and views
- [x] Power BI dashboard specification, DAX, slicers, drill-through instructions
- [x] Data-quality report template
- [x] Insights summary template
- [x] GitHub publishing instructions
- [x] Demo video script and recording checklist
- [ ] Actual dataset downloaded and processed
- [ ] Oracle scripts executed and validated
- [ ] Power BI `.pbix` built and validated
- [ ] Final findings populated from real results
- [ ] GitHub repository published
- [ ] Demo video recorded

## Important analytical caution

This is observational HR data. Differences between groups are associations, not proof that a particular factor caused an employee to leave. Avoid causal language and avoid using the model to make individual employment decisions.
