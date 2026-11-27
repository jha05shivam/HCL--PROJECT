# Load CSV with Oracle SQL*Loader

1. Install Oracle Database and Oracle Client tools including SQL*Loader.
2. Run `01_create_tables.sql` in SQL Developer or SQL*Plus.
3. Edit `load_employee_attrition.ctl` and replace the input CSV path with the full path to your downloaded dataset.
4. Open Command Prompt in the `Oracle_SQL` folder and run:

```bash
sqlldr username/password@//localhost:1521/ORCLPDB1 control=load_employee_attrition.ctl log=load.log bad=load.bad
```

Change the connection string to match your Oracle service. Do not put real passwords into a public GitHub repository.

The control file assumes the standard IBM HR CSV column order and a header row. If your downloaded CSV differs, inspect its header and adjust the control file before loading.
