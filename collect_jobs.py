"""Project 42, step 1: collect data/AI job postings in India from Adzuna.

Set ADZUNA_APP_ID and ADZUNA_APP_KEY (free at developer.adzuna.com), then run:
    python collect_jobs.py
"""
import os
import sqlite3
import time
from datetime import date

import requests

ROLES = ["data analyst", "data scientist", "business analyst", "data engineer"]
CITIES = ["Pune", "Mumbai", "Bangalore", "Hyderabad"]
PAGES = 1  # up to 50 results; 16 calls per run
URL = "https://api.adzuna.com/v1/api/jobs/in/search/{page}"
DB = "jobs.db"


def fetch(role, city, page, app_id, app_key):
    params = {"app_id": app_id, "app_key": app_key, "what_phrase": role,
              "where": city, "results_per_page": 50}
    r = requests.get(URL.format(page=page), params=params, timeout=30)
    if not r.ok:  # do not print the URL, it contains your key
        raise RuntimeError(f"Adzuna returned HTTP {r.status_code}")
    return r.json().get("results", [])


def to_row(job, role, city):
    return (str(job["id"]), role, city, job.get("title"),
            job.get("company", {}).get("display_name"),
            job.get("location", {}).get("display_name"),
            job.get("description"), job.get("salary_min"), job.get("salary_max"),
            str(job.get("salary_is_predicted", "")), job.get("created"),
            job.get("redirect_url"), date.today().isoformat())


def save(con, rows):
    con.execute("""CREATE TABLE IF NOT EXISTS jobs (
        job_id TEXT, role TEXT, city TEXT, title TEXT, company TEXT,
        location TEXT, description TEXT, salary_min REAL, salary_max REAL,
        salary_is_predicted TEXT, created TEXT, url TEXT, first_seen TEXT,
        PRIMARY KEY (job_id, role, city))""")
    before = con.total_changes
    con.executemany(f"INSERT OR IGNORE INTO jobs VALUES ({','.join('?' * 13)})", rows)
    con.commit()
    return con.total_changes - before


def main():
    app_id, app_key = os.environ["ADZUNA_APP_ID"], os.environ["ADZUNA_APP_KEY"]
    con = sqlite3.connect(DB)
    for role in ROLES:
        for city in CITIES:
            added = 0
            for page in range(1, PAGES + 1):
                results = fetch(role, city, page, app_id, app_key)
                added += save(con, [to_row(j, role, city) for j in results])
                time.sleep(3)  # stay gentle with the free API
                if len(results) < 50:
                    break
            print(f"{role} | {city}: {added} new")
    con.close()


if __name__ == "__main__":
    main()
