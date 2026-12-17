
def transform_weather(data, city):
    current = data["current"]

    return {
        "city": city,
        "temperature": current["temperature_2m"],
        "humidity": current["relative_humidity_2m"],
        "wind_speed": current["wind_speed_10m"],
        "recorded_at": current["time"] + "Z"
    }