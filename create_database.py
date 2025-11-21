import sqlite3

conn = sqlite3.connect("sentiment.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS youtube_comments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    comment TEXT,
    cleaned TEXT,
    sentiment TEXT
)
""")

conn.commit()
conn.close()

print("SQLite database and table created!")
