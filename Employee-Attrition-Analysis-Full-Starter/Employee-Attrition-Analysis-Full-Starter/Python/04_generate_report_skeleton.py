from pathlib import Path
import pandas as pd
from config import REPORTS_DIR

kpi_file = REPORTS_DIR / "overall_kpis.csv"
if not kpi_file.exists():
    raise FileNotFoundError("Run 03_exploratory_analysis.py first.")

kpis = pd.read_csv(kpi_file)
lines = [
    "# Initial Insights Summary",
    "",
    "> Replace this note with evidence-based observations from the generated tables and charts.",
    "> Do not claim causes from descriptive group comparisons.",
    "",
    "## Overall KPIs",
    "",
    kpis.to_markdown(index=False),
    "",
    "## Findings to investigate",
    "",
    "- Which department has the highest within-department attrition rate?",
    "- Which tenure band has the highest within-band attrition rate?",
    "- Are counts and rates telling different stories?",
    "- Do gender or overtime groups show differences worth further investigation?",
    "",
    "## Limitations",
    "",
    "- This is a snapshot dataset, not a longitudinal employee history.",
    "- Group differences are descriptive associations, not proof of causes.",
    "- Small group sizes can produce unstable percentages.",
]
(REPORTS_DIR / "insights_summary_draft.md").write_text("\n".join(lines), encoding="utf-8")
print("Created Reports/generated/insights_summary_draft.md")
