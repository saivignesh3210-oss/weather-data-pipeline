import pandas as pd
import sqlite3

from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "weather.db"

def load_data():

    with sqlite3.connect(DB_PATH) as conn:

        df = pd.read_sql_query(
        "SELECT * FROM weather_records",
        conn
        )

    return df

if __name__ == "__main__":

    df = load_data()

    print(df)    