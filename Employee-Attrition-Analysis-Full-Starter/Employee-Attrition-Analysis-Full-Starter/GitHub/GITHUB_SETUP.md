# Publish this project to GitHub

1. Create a new public repository on GitHub named `employee-attrition-analysis`.
2. Do not upload private credentials or employee-level sensitive data.
3. In VS Code, open the project root terminal.
4. Run:

```bash
git init
git add .
git status
git commit -m "Initial employee attrition analysis project"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/employee-attrition-analysis.git
git push -u origin main
```

Replace `YOUR_USERNAME` with your GitHub username.

## Before publishing

- Check `.gitignore`.
- Do not commit database passwords, connection strings, or personal data.
- Check the dataset's license/terms before redistributing it. Prefer documenting the download source rather than committing the raw dataset.
- Add screenshots of your actual Power BI report after building it.
- Update README status checkboxes honestly.
