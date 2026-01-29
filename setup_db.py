import sqlite3
import pandas as pd

# Load CSV
df = pd.read_csv("movies.csv")

# --- Data Cleaning ---
df.columns = df.columns.str.lower()

# Fill missing text fields
text_columns = ["title", "genre", "description", "director", "actor"]
for col in text_columns:
    df[col] = df[col].fillna("Unknown")

# Clean year
df["year"] = pd.to_numeric(df["year"], errors="coerce").fillna(0).astype(int)

# Clean runtime (if exists)
if "runtime" in df.columns:
    df["runtime"] = pd.to_numeric(df["runtime"], errors="coerce").fillna(0).astype(int)

# Connect to SQLite
conn = sqlite3.connect("movies.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS movies (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    genre TEXT,
    description TEXT,
    director TEXT,
    actor TEXT,
    year INTEGER,
    runtime INTEGER
)
""")

# Insert data
df.to_sql("movies", conn, if_exists="replace", index=False)

conn.commit()
conn.close()

print("✅ Database created and populated successfully.")