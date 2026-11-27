-- Overall KPI counts and attrition rate
SELECT
    COUNT(*) AS total_employees,
    SUM(CASE WHEN ATTRITION = 'Yes' THEN 1 ELSE 0 END) AS employees_left,
    SUM(CASE WHEN ATTRITION = 'No' THEN 1 ELSE 0 END) AS active_employees,
    ROUND(
        100 * SUM(CASE WHEN ATTRITION = 'Yes' THEN 1 ELSE 0 END) / NULLIF(COUNT(*), 0),
        2
    ) AS attrition_rate_pct
FROM HR_ATTRITION_STG;

-- Department-level attrition rate (correct within-department denominator)
SELECT
    DEPARTMENT,
    COUNT(*) AS total_employees,
    SUM(CASE WHEN ATTRITION = 'Yes' THEN 1 ELSE 0 END) AS employees_left,
    ROUND(
        100 * SUM(CASE WHEN ATTRITION = 'Yes' THEN 1 ELSE 0 END) / NULLIF(COUNT(*), 0),
        2
    ) AS attrition_rate_pct
FROM HR_ATTRITION_STG
GROUP BY DEPARTMENT
ORDER BY attrition_rate_pct DESC;

-- Attrition by tenure band
SELECT
    CASE
        WHEN YEARS_AT_COMPANY <= 1 THEN '0-1'
        WHEN YEARS_AT_COMPANY <= 3 THEN '2-3'
        WHEN YEARS_AT_COMPANY <= 5 THEN '4-5'
        WHEN YEARS_AT_COMPANY <= 10 THEN '6-10'
        ELSE '10+'
    END AS tenure_band,
    COUNT(*) AS total_employees,
    SUM(CASE WHEN ATTRITION = 'Yes' THEN 1 ELSE 0 END) AS employees_left,
    ROUND(
        100 * SUM(CASE WHEN ATTRITION = 'Yes' THEN 1 ELSE 0 END) / NULLIF(COUNT(*), 0),
        2
    ) AS attrition_rate_pct
FROM HR_ATTRITION_STG
GROUP BY
    CASE
        WHEN YEARS_AT_COMPANY <= 1 THEN '0-1'
        WHEN YEARS_AT_COMPANY <= 3 THEN '2-3'
        WHEN YEARS_AT_COMPANY <= 5 THEN '4-5'
        WHEN YEARS_AT_COMPANY <= 10 THEN '6-10'
        ELSE '10+'
    END
ORDER BY MIN(YEARS_AT_COMPANY);

-- By job role
SELECT
    JOB_ROLE,
    COUNT(*) AS total_employees,
    SUM(CASE WHEN ATTRITION = 'Yes' THEN 1 ELSE 0 END) AS employees_left,
    ROUND(100 * SUM(CASE WHEN ATTRITION = 'Yes' THEN 1 ELSE 0 END) /
          NULLIF(COUNT(*), 0), 2) AS attrition_rate_pct
FROM HR_ATTRITION_STG
GROUP BY JOB_ROLE
ORDER BY attrition_rate_pct DESC;

-- Overtime comparison
SELECT
    OVERTIME,
    COUNT(*) AS total_employees,
    SUM(CASE WHEN ATTRITION = 'Yes' THEN 1 ELSE 0 END) AS employees_left,
    ROUND(100 * SUM(CASE WHEN ATTRITION = 'Yes' THEN 1 ELSE 0 END) /
          NULLIF(COUNT(*), 0), 2) AS attrition_rate_pct
FROM HR_ATTRITION_STG
GROUP BY OVERTIME
ORDER BY OVERTIME;
