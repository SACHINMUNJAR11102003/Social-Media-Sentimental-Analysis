import sqlite3
import pandas as pd

df = pd.read_csv("sentiment_output.csv")

conn = sqlite3.connect("sentiment.db")
cursor = conn.cursor()

for _, row in df.iterrows():
    cursor.execute("""
        INSERT INTO youtube_comments (comment, cleaned, sentiment)
        VALUES (?, ?, ?)
    """, (row["comment"], row["cleaned"], row["sentiment"]))

conn.commit()
conn.close()

print("Data loaded into SQLite database successfully!")
