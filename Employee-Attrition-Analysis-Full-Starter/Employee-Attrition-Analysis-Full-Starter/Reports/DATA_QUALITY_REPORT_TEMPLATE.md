# Data Quality Report

**Dataset:** IBM HR Analytics Employee Attrition  
**Source:** Kaggle dataset link in README  
**Run date:** [fill in]  
**Analyst:** [fill in]

## Validation summary

Populate this section from `Reports/generated/cleaning_summary.csv` and `missing_values.csv`.

| Check | Result | Action / note |
|---|---:|---|
| Rows before cleaning | [ ] | |
| Rows after cleaning | [ ] | |
| Exact duplicates removed | [ ] | |
| Missing cells retained | [ ] | |
| Duplicate EmployeeNumber values | [ ] | |
| Unexpected Attrition values | [ ] | |

## Checks to document

- Missing values by column
- Duplicate employee identifiers
- Valid Attrition values (`Yes` / `No`)
- Numeric columns parsed successfully
- Implausible values or outliers reviewed
- Small groups that may produce unstable percentages

## Cleaning decisions

- Exact duplicate rows are removed.
- Text values are trimmed.
- Missing values are not automatically imputed.
- Outliers are not automatically deleted; investigate and document them.

## Limitations

State the exact limitations found after inspecting the actual file. Do not leave generic assumptions as if they were verified findings.
