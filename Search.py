import csv
import json
import re
import urllib.request

COMPANIES = ["stripe", "cloudflare", "databricks", "figma"]

CATEGORIES = {
    "Software Engineering": r"software|developer|back.?end|front.?end|full.?stack",
    "IT Help Desk": r"help ?desk|service desk|\bIT\b|technical support",
    "Cybersecurity": r"cyber|information security|security (engineer|analyst)",
    "AI/ML": r"machine learning|\bAI\b|\bML\b",
}

def categorize(title):
    if not re.search(r"\bintern(ship)?\b", title, re.I):
        return None
    for name, pattern in CATEGORIES.items():
        if re.search(pattern, title, 0 if name == "IT Help Desk" else re.I):
            return name
    return None

def fetch(company):
    url = f"https://boards-api.greenhouse.io/v1/boards/{company}/jobs"
    with urllib.request.urlopen(url, timeout=20) as response:
        return json.load(response)["jobs"]

results = []
for company in COMPANIES:
    try:
        jobs = fetch(company)
    except Exception as error:
        print(f"Skipped {company}: {error}")
        continue
    print(f"{company}: checked {len(jobs)} jobs")
    for job in jobs:
        category = categorize(job["title"])
        if category:
            results.append([category, company, job["title"], job["absolute_url"]])

with open("jobs.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["category", "company", "title", "link"])
    writer.writerows(results)

print(f"Saved {len(results)} internships to jobs.csv")
