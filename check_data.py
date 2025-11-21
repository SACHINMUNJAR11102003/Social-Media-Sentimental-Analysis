import sqlite3
import pandas as pd

conn = sqlite3.connect("sentiment.db")

df = pd.read_sql_query("SELECT * FROM youtube_comments", conn)

print(df.head())
conn.close()
