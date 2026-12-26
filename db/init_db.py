import sqlite3

conn = sqlite3.connect("db/jobs.db")
conn.execute("""
CREATE TABLE IF NOT EXISTS jobs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    company TEXT NOT NULL,
    location TEXT NOT NULL,
    required_skills TEXT NOT NULL,
    description TEXT NOT NULL
)
""")
conn.commit()
conn.close()
print("DB ready")
