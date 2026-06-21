import openpyxl
import re

wb = openpyxl.load_workbook("GRAPHONE_SOURCES.xlsx", data_only=True)

# 1. Get companies
companies_sheet = wb['Companies']
companies = []
for row in list(companies_sheet.iter_rows(values_only=True))[1:]:
    if row[0]:
        companies.append(row[0].strip())

# 2. Analyze articles
articles_sheet = wb['Articles']
rows = list(articles_sheet.iter_rows(values_only=True))[1:]

job_keywords = ["hiring", "careers", "career", "job opening", "we are hiring", "job post", "recruitment", "internship", "interns"]
funding_keywords = ["funding", "raises", "raised", "seed-round", "series-a", "series-b", "series-c", "series-d", "series-e", "series-f", "valuation", "seed round", "funding round"]

job_articles = []
funding_articles = []

for idx, r in enumerate(rows, 2):
    if not any(cell is not None for cell in r):
        continue
    source, title, url, content, pub_date, author, scraped_at = r[:7]
    title_str = str(title or "")
    url_str = str(url or "")
    content_str = str(content or "")

    title_lower = title_str.lower()
    url_lower = url_str.lower()

    # Heuristics for Job
    # URL has career/job paths OR Title has job keywords
    is_job = any(k in url_lower or k in title_lower for k in ["/jobs/", "/careers/", "/career/", "hiring", "job opening", "we are hiring", "job post", "recruitment", "interns"])
    if is_job:
        # Filter out false positives
        if any(x in title_lower for x in ["github ci", "unsloth", "processing large jobs", "release", "commit", "tutorial", "guide", "how to"]):
            is_job = False
        if "interns" in title_lower or "we are hiring" in title_lower:
            is_job = True

    # Heuristics for Funding
    is_funding = any(k in url_lower or k in title_lower for k in funding_keywords)
    if is_funding:
        # Filter out false positives
        if any(x in title_lower for x in ["evaluation", "benchmark", "guide", "security", "playbook", "summary", "part", "ruling", "policy", "regulat"]):
            is_funding = False

    if is_job:
        job_articles.append((idx, title_str, url_str))
    elif is_funding:
        funding_articles.append((idx, title_str, url_str))

with open("scratch_analyze_output.txt", "w", encoding="utf-8") as f:
    f.write(f"Total companies in sheet: {len(companies)}\n")
    f.write(f"Companies: {companies}\n\n")
    f.write(f"Found {len(job_articles)} Job articles:\n")
    for idx, title, url in job_articles:
        f.write(f"  Row {idx}: {title} ({url})\n")
    f.write(f"\nFound {len(funding_articles)} Funding articles:\n")
    for idx, title, url in funding_articles:
        f.write(f"  Row {idx}: {title} ({url})\n")

print(f"Analysis complete. Results written to scratch_analyze_output.txt. Jobs: {len(job_articles)}, Funding: {len(funding_articles)}")
