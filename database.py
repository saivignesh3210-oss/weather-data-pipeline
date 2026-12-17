import sqlite3
from pathlib import Path

DB_path = Path(__file__).resolve().parent / "weather.db"


def create_table():

    with sqlite3.connect(DB_path) as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS weather_records(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                city TEXT NOT NULL,
                temperature REAL NOT NULL,
                humidity INTEGER NOT NULL,
                wind_speed REAL NOT NULL,
                recorded_at TEXT NOT NULL,
                fetched_at TEXT DEFAULT CURRENT_TIMESTAMP,
                UNIQUE(city, recorded_at)
            )
        """)

        columns = {
            row[1] for row in conn.execute(
                "PRAGMA table_info(weather_records)"
            )
        }
        if "tempurature" in columns and "temperature" not in columns:
            conn.execute(
                "ALTER TABLE weather_records "
                "RENAME COLUMN tempurature TO temperature"
            )


def save_weather(data):

    with sqlite3.connect(DB_path) as conn:

        conn.execute("""
            INSERT INTO weather_records(
                city,
                temperature,
                humidity,
                wind_speed,
                recorded_at
            )
            VALUES (?, ?, ?, ?, ?)
            ON CONFLICT(city, recorded_at) DO NOTHING
        """, (
            data["city"],
            data["temperature"],
            data["humidity"],
            data["wind_speed"],
            data["recorded_at"]
        ))

def get_weather():
        with sqlite3.connect(DB_path) as conn:

            cursor = conn.execute("""
                SELECT * FROM weather_records
            """)

            return cursor.fetchall()  