# Data & AI Job Demand Analyzer

Which skills do job ads for data roles mention in Pune, Mumbai, Bangalore and Hyderabad?

![Dashboard](dashboard.png)

## Tools
Python (requests, pandas), SQLite, SQL, Power BI

## Data
794 job records collected from the Adzuna API in December 2026, for four roles: data analyst, data scientist, business analyst and data engineer.

## Steps
1. `collect_jobs.py` collects job ads and stores them in SQLite.
2. `connect_db.py` explores the data.
3. `skills.py` finds 10 skills in each description using whole-word matching.
4. Power BI shows skills, companies, cities and roles, with filters.

## Findings (job ads mentioning each skill)
| Skill | Ads |
|---|---|
| SQL | 140 |
| Python | 121 |
| Machine Learning | 76 |
| AWS | 40 |
| Azure | 31 |

## Limitations
- Up to 50 ads were collected per role and city, so city and role totals do not measure market demand.
- Descriptions are shortened by the API, so skills are undercounted.
- Keyword matching can miss or misread some mentions.
- This is a single snapshot, so it shows no trend.

## How to run
1. `pip install requests pandas matplotlib`
2. Set your own `ADZUNA_APP_ID` and `ADZUNA_APP_KEY` as environment variables.
3. `python collect_jobs.py`

The raw data is not included in this repository.
