import requests
import json
import time


def fetch_weather(latitude, longitude):

    url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,relative_humidity_2m,wind_speed_10m",
        "timezone": "GMT"
    }
    max_attempts = 3
    retry_codes = (429, 500, 502, 503, 504)
    for attempt in range(1,max_attempts+1):

        try:

            response = requests.get(
                url,
                params=params,
                timeout=15
            )

            response.raise_for_status()

        except (
            requests.exceptions.ConnectionError,
            requests.exceptions.Timeout,
            requests.exceptions.HTTPError
        )  as e:

            delay = 2 ** attempt

            if isinstance(e, requests.exceptions.HTTPError):
                if e.response.status_code not in retry_codes:
                    raise

                retry_after = e.response.headers.get("Retry-After")

                if retry_after and retry_after.isdigit():
                    delay = max(delay, int(retry_after))

            print(f"Attempt {attempt} failed: {e}")

            if attempt == max_attempts:
                raise
            print(f"retrying in {delay} seconds...")
            time.sleep(delay)

        else:
            return response.json()               

   


if __name__ == "__main__":
    data = fetch_weather(52.52, 13.41)
    print(json.dumps(data, indent=4, ensure_ascii=False))