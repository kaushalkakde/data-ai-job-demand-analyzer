
# ==========================================================
# PROJECT 42: DATA AND AI JOB DEMAND ANALYZER
# COMPLETE EDA AND DATA VISUALIZATION
# ==========================================================

import pandas as pd
import matplotlib.pyplot as plt
import os

# ==========================================================
# 1. LOAD DATASET
# ==========================================================

df = pd.read_csv("jobs_cleaned.csv")

print("\n========== PROJECT 42: EDA ==========")

# ==========================================================
# 2. DATASET OVERVIEW
# ==========================================================

print("\n========== DATASET OVERVIEW ==========")

print("\nDATASET SHAPE:")
print(df.shape)

print("\nFIRST 5 RECORDS:")
print(df.head())

print("\nDATASET INFORMATION:")
df.info()

print("\nMISSING VALUES:")
print(df.isnull().sum())

# ==========================================================
# 3. JOBS BY CITY
# ==========================================================

print("\n========== JOBS BY CITY ==========")

city_jobs = df["city"].value_counts()

print(city_jobs)

# ==========================================================
# 4. JOBS BY ROLE
# ==========================================================

print("\n========== JOBS BY ROLE ==========")

role_jobs = df["role"].value_counts()

print(role_jobs)

# ==========================================================
# 5. TOP 10 HIRING COMPANIES
# ==========================================================

print("\n========== TOP 10 COMPANIES ==========")

company_jobs = df["company"].value_counts().head(10)

print(company_jobs)

# ==========================================================
# 6. JOB ROLE VS CITY
# ==========================================================

print("\n========== ROLE VS CITY ==========")

role_city = pd.crosstab(
    df["role"],
    df["city"]
)

print(role_city)

# ==========================================================
# 7. OVERALL SALARY ANALYSIS
# ==========================================================

print("\n========== SALARY ANALYSIS ==========")

print("\nAVERAGE MINIMUM SALARY:")
print(df["salary_min"].mean())

print("\nAVERAGE MAXIMUM SALARY:")
print(df["salary_max"].mean())

print("\nMEDIAN MINIMUM SALARY:")
print(df["salary_min"].median())

print("\nMEDIAN MAXIMUM SALARY:")
print(df["salary_max"].median())

print("\nSALARY STATISTICS:")
print(df[["salary_min", "salary_max"]].describe())

# ==========================================================
# 8. SALARY BY ROLE
# ==========================================================

print("\n========== SALARY BY ROLE ==========")

salary_role = df.groupby("role")[
    ["salary_min", "salary_max"]
].mean()

print(salary_role.round(2))

# ==========================================================
# 9. SALARY BY CITY
# ==========================================================

print("\n========== SALARY BY CITY ==========")

salary_city = df.groupby("city")[
    ["salary_min", "salary_max"]
].mean()

print(salary_city.round(2))

# ==========================================================
# 10. SKILL DEMAND ANALYSIS
# ==========================================================

print("\n========== SKILL DEMAND ANALYSIS ==========")

skills = [
    "SQL",
    "Python",
    "Machine Learning",
    "Excel",
    "AWS",
    "Azure",
    "Statistics",
    "Power BI",
    "Java",
    "Tableau"
]

total_jobs = len(df)

skill_results = []

for skill in skills:

    count = df["description"].str.contains(
        skill,
        case=False,
        na=False,
        regex=False
    ).sum()

    percentage = (count / total_jobs) * 100

    skill_results.append({
        "Skill": skill,
        "Demand": count,
        "Percentage": round(percentage, 2)
    })

skill_df = pd.DataFrame(skill_results)

skill_df = skill_df.sort_values(
    by="Demand",
    ascending=False
)

print(skill_df.to_string(index=False))

# ==========================================================
# 11. PREDICTED SALARY ANALYSIS
# ==========================================================

print("\n========== PREDICTED SALARIES ==========")

print(df["salary_is_predicted"].value_counts())

# ==========================================================
# 12. FINAL PROJECT SUMMARY
# ==========================================================

print("\n========== FINAL SUMMARY ==========")

print("Total job records:", len(df))

print("Total cities:", df["city"].nunique())

print("Total roles:", df["role"].nunique())

print("Total companies:", df["company"].nunique())

print("Total jobs with minimum salary:",
      df["salary_min"].notna().sum())

print("Total jobs with maximum salary:",
      df["salary_max"].notna().sum())

# ==========================================================
# 13. EXPORT ANALYSIS REPORTS
# ==========================================================

os.makedirs("reports", exist_ok=True)

city_jobs.to_csv("reports/jobs_by_city.csv")

role_jobs.to_csv("reports/jobs_by_role.csv")

company_jobs.to_csv("reports/top_companies.csv")

role_city.to_csv("reports/role_vs_city.csv")

salary_role.to_csv("reports/salary_by_role.csv")

salary_city.to_csv("reports/salary_by_city.csv")

skill_df.to_csv(
    "reports/skill_demand.csv",
    index=False
)

print("\nALL ANALYSIS REPORTS EXPORTED!")

# ==========================================================
# 14. CREATE CHARTS FOLDER
# ==========================================================

os.makedirs("charts", exist_ok=True)

# CHART 1: JOBS BY CITY

plt.figure(figsize=(9, 5))

city_jobs.plot(kind="bar")

plt.title("Job Listings by City")

plt.xlabel("City")

plt.ylabel("Number of Jobs")

plt.xticks(rotation=0)

plt.tight_layout()

plt.savefig("charts/jobs_by_city.png")

plt.close()

# CHART 2: JOBS BY ROLE

plt.figure(figsize=(9, 5))

role_jobs.plot(kind="bar")

plt.title("Job Listings by Role")

plt.xlabel("Job Role")

plt.ylabel("Number of Jobs")

plt.xticks(rotation=20)

plt.tight_layout()

plt.savefig("charts/jobs_by_role.png")

plt.close()

# CHART 3: TOP 10 COMPANIES

plt.figure(figsize=(10, 6))

company_jobs.sort_values().plot(kind="barh")

plt.title("Top 10 Hiring Companies")

plt.xlabel("Number of Jobs")

plt.ylabel("Company")

plt.tight_layout()

plt.savefig("charts/top_companies.png")

plt.close()

# CHART 4: SKILL DEMAND

plt.figure(figsize=(10, 6))

skill_df.sort_values("Demand").plot(
    x="Skill",
    y="Demand",
    kind="barh",
    legend=False
)

plt.title("Most Demanded Technical Skills")

plt.xlabel("Number of Job Descriptions")

plt.ylabel("Skills")

plt.tight_layout()

plt.savefig("charts/skill_demand.png")

plt.close()

# CHART 5: AVERAGE MAXIMUM SALARY BY ROLE

plt.figure(figsize=(10, 5))

salary_role["salary_max"].plot(kind="bar")

plt.title("Average Maximum Salary by Role")

plt.xlabel("Job Role")

plt.ylabel("Average Salary (INR)")

plt.xticks(rotation=20)

plt.tight_layout()

plt.savefig("charts/salary_by_role.png")

plt.close()

# ==========================================================
# 15. COMPLETION MESSAGE
# ==========================================================

print("\n========== VISUALIZATION COMPLETED ==========")

print("1. Jobs by City")
print("2. Jobs by Role")
print("3. Top 10 Companies")
print("4. Skill Demand")
print("5. Salary by Role")

print("\nAll 5 charts saved in charts folder.")

print("All reports saved in reports folder.")

print("\nPROJECT 42 EDA COMPLETED SUCCESSFULLY!")

