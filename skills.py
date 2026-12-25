import re
import pandas as pd

# Whole words only. "Excel" must be capitalised and not used as a verb ("Excel in").
SKILLS = {
    "SQL": r"(?i)\bSQL\b",
    "Python": r"(?i)\bpython\b",
    "Machine Learning": r"(?i)\bmachine[\s-]+learning\b",
    "Excel": r"\b(?:Excel|EXCEL)\b(?!\s+(?:in|at)\b)",
    "AWS": r"(?i)\bAWS\b",
    "Azure": r"(?i)\bazure\b",
    "Statistics": r"(?i)\bstatistics\b",
    "Power BI": r"(?i)\bpower\s?bi\b",
    "Java": r"(?i)\bjava\b",
    "Tableau": r"(?i)\btableau\b",
}


def find_skills(text):
    return [name for name, pattern in SKILLS.items() if re.search(pattern, str(text))]


if __name__ == "__main__":
    df = pd.read_csv("jobs_cleaned.csv")
    rows = [(job_id, skill)
            for job_id, text in zip(df["job_id"], df["description"])
            for skill in find_skills(text)]
    out = pd.DataFrame(rows, columns=["job_id", "skill"]).drop_duplicates()
    out.to_csv("job_skills.csv", index=False)
    print(out["skill"].value_counts().to_string())
    print("job_skills.csv saved")
