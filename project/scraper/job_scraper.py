import json
from scraper.job_scraper import fetch_jobs
from notifier.email_alert import send_email
from database.db import job_exists, save_job

with open("config/preferences.json") as f:
    prefs = json.load(f)

jobs = fetch_jobs()

for job in jobs:
    title_match = prefs["job_title"].lower() in job["title"].lower()
    location_match = prefs["location"].lower() in job["location"].lower()

    if title_match and location_match:
        if not job_exists(job["id"]):
            save_job(job)
            send_email(prefs["email"], job)
            print("New job saved & notified:", job["title"])
