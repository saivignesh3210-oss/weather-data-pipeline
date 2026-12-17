# Weather Data Pipeline

A small Python pipeline that fetches current weather for selected Indian cities from the [Open-Meteo Forecast API](https://open-meteo.com/), transforms the response, and stores the results in a local SQLite database.

## Features

- Retrieves current temperature, relative humidity, and wind speed.
- Processes configured cities concurrently.
- Retries transient connection and timeout failures with exponential backoff.
- Stores records in SQLite and avoids duplicate city/timestamp entries.
- Writes pipeline progress and errors to both the console and `pipeline.log`.

## Data flow

1. `config.py` provides city names and latitude/longitude coordinates.
2. `pipeline.py` requests weather for each city through `api_client.py`.
3. `transform.py` maps the API response to the project’s record format.
4. `database.py` creates the `weather_records` table and stores each record.
5. `analysis.py` loads stored records into a pandas DataFrame for inspection.

The database table contains `city`, `temperature`, `humidity`, `wind_speed`, `recorded_at`, and `fetched_at` fields. A unique constraint on `(city, recorded_at)` prevents duplicate records for the same observation time.

## Requirements

- Python 3.11 or later
- Packages listed in `requirements.txt`
- Internet access to reach the Open-Meteo API

The pipeline does not require an API key. The optional `analysis.py` script uses pandas, which is included in `requirements.txt`.

## Setup

From the project directory, create and activate a virtual environment:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Run the pipeline

```powershell
python pipeline.py
```

The script fetches weather for the cities in `config.py` and saves the observations to `weather.db` in the project directory. It creates the database table if it does not already exist. The process exits with a non-zero status if database initialization fails or one or more city requests fail.

To print the saved records as a pandas DataFrame:

```powershell
python analysis.py
```

## Tests

Run the unit tests with:

```powershell
python -m unittest discover -s test -v
```

The tests cover the weather transformation and retry behavior in the API client.

## Project files

| File | Purpose |
| --- | --- |
| `api_client.py` | Calls the Open-Meteo API and handles request retries. |
| `config.py` | Defines the cities and coordinates to process. |
| `database.py` | Creates the SQLite table and saves or reads weather records. |
| `pipeline.py` | Coordinates fetching, transformation, persistence, and logging. |
| `transform.py` | Converts API data into a database-ready record. |
| `analysis.py` | Loads database records into a pandas DataFrame. |
| `test/` | Unit tests for project functionality. |
| `requirements.txt` | Pinned Python package dependencies. |

`weather.db` and `pipeline.log` are generated locally when the pipeline runs. Avoid committing those runtime files or the `.venv` directory unless you specifically intend to publish them.