import os
import csv
import sqlite3

def load_to_csv(ti, csv_path):
    row = ti.xcom_pull(task_ids="transform")
    header = row.keys()
    file_exists = os.path.exists(csv_path)

    with open(csv_path, mode="a", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=header)
        if not file_exists:
            writer.writeheader()
        writer.writerow(row)

def load_to_sqlite(ti, db_path):
    row = ti.xcom_pull(task_ids="transform")
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS weather (
            timestamp TEXT,
            temperature REAL,
            humidity INTEGER,
            conditions TEXT
        )
    """)
    cursor.execute("""
        INSERT INTO weather (timestamp, temperature, humidity, conditions)
        VALUES (?, ?, ?, ?)
    """, (row["timestamp"], row["temperature"], row["humidity"], row["conditions"]))
    conn.commit()
    conn.close()