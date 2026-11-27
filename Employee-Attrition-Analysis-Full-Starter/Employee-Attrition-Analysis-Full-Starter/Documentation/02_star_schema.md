# Proposed Star Schema

The source dataset is a single flat employee snapshot. For analytics, use a fact table with descriptive dimensions. The source does not contain a reliable date dimension, so do not invent historical snapshots.

## Grain

One row per employee record in the source dataset.

## Tables

### FACT_EMPLOYEE
- EmployeeNumber (primary key / source identifier)
- Age
- AttritionFlag
- DailyRate
- DistanceFromHome
- Education
- EmployeeCount
- EnvironmentSatisfaction
- HourlyRate
- JobInvolvement
- JobLevel
- JobSatisfaction
- MonthlyIncome
- MonthlyRate
- NumCompaniesWorked
- PercentSalaryHike
- PerformanceRating
- RelationshipSatisfaction
- StockOptionLevel
- TotalWorkingYears
- TrainingTimesLastYear
- WorkLifeBalance
- YearsAtCompany
- YearsInCurrentRole
- YearsSinceLastPromotion
- YearsWithCurrManager
- DepartmentKey
- JobKey
- DemographicKey
- WorkKey

### DIM_DEPARTMENT
- DepartmentKey (PK)
- Department

### DIM_JOB
- JobKey (PK)
- JobRole
- JobLevel

### DIM_DEMOGRAPHIC
- DemographicKey (PK)
- Gender
- MaritalStatus
- Education
- EducationField
- AgeBand (derived in reporting layer)

### DIM_WORK
- WorkKey (PK)
- BusinessTravel
- OverTime
- StockOptionLevel

The supplied Oracle starter scripts use a practical normalized staging table plus a reporting view. This diagram is the conceptual Power BI star-schema proposal. You can implement surrogate dimension keys as an extension after the basic pipeline works.

## Diagram (Mermaid)

```mermaid
erDiagram
    DIM_DEPARTMENT ||--o{ FACT_EMPLOYEE : groups
    DIM_JOB ||--o{ FACT_EMPLOYEE : describes
    DIM_DEMOGRAPHIC ||--o{ FACT_EMPLOYEE : profiles
    DIM_WORK ||--o{ FACT_EMPLOYEE : describes

    DIM_DEPARTMENT {
        int DepartmentKey PK
        string Department
    }
    DIM_JOB {
        int JobKey PK
        string JobRole
        int JobLevel
    }
    DIM_DEMOGRAPHIC {
        int DemographicKey PK
        string Gender
        string MaritalStatus
        string EducationField
    }
    DIM_WORK {
        int WorkKey PK
        string BusinessTravel
        string OverTime
    }
    FACT_EMPLOYEE {
        int EmployeeNumber PK
        int DepartmentKey FK
        int JobKey FK
        int DemographicKey FK
        int WorkKey FK
        string AttritionFlag
        int YearsAtCompany
        number MonthlyIncome
        int Age
    }
```

## Power BI relationship guidance

Use one-to-many relationships from each dimension to the fact table, with single-direction filtering from dimension to fact. If you keep the raw flat table for the first version, that is acceptable for a beginner MVP; document that it is a flat model rather than claiming it is a star schema.
