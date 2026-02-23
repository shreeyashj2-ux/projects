import sqlite3
from datetime import datetime

conn = sqlite3.connect("database/jobs.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS jobs (
    id TEXT PRIMARY KEY,
    title TEXT,
    company TEXT,
    location TEXT,
    link TEXT,
    status TEXT,
    applied_date TEXT
)
""")
conn.commit()


def job_exists(job_id):
    cursor.execute("SELECT 1 FROM jobs WHERE id=?", (job_id,))
    return cursor.fetchone() is not None


def save_job(job):
    cursor.execute("""
    INSERT INTO jobs VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        job["id"],
        job["title"],
        job["company"],
        job["location"],
        job["link"],
        "NOT_APPLIED",
        ""
    ))
    conn.commit()


def mark_as_applied(job_id):
    date = datetime.now().strftime("%Y-%m-%d")
    cursor.execute("""
    UPDATE jobs
    SET status=?, applied_date=?
    WHERE id=?
    """, ("APPLIED", date, job_id))
    conn.commit()


def update_status(job_id, status):
    cursor.execute("""
    UPDATE jobs
    SET status=?
    WHERE id=?
    """, (status, job_id))
    conn.commit()


def get_summary():
    cursor.execute("SELECT status, COUNT(*) FROM jobs GROUP BY status")
    return cursor.fetchall()

print("Program started successfully!")