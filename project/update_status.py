import requests
from bs4 import BeautifulSoup

def fetch_jobs():
    url = "https://remoteok.com/remote-dev-jobs"
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(url, headers=headers)

    soup = BeautifulSoup(response.text, "html.parser")
    jobs = []

    for row in soup.find_all("tr", class_="job"):
        job_id = row.get("data-id")
        title = row.get("data-position")
        company = row.get("data-company")
        location = row.get("data-location")
        link = "https://remoteok.com" + row.get("data-url")

        if job_id and title:
            jobs.append({
                "id": job_id,
                "title": title,
                "company": company,
                "location": location,
                "link": link
            })

    return jobs
