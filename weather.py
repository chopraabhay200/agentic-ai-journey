import requests

city = input("City: ").strip()

# Call 1: city name -> latitude and longitude
geo = requests.get(
    "https://geocoding-api.open-meteo.com/v1/search",
    params={"name": city, "count": 1},
    timeout=10,
)
geo.raise_for_status()

results = geo.json().get("results")
if not results:
    raise SystemExit(f"Couldn't find '{city}'. Check the spelling.")
place = results[0]

# Call 2: coordinates -> 3-day forecast
forecast = requests.get(
    "https://api.open-meteo.com/v1/forecast",
    params={
        "latitude": place["latitude"],
        "longitude": place["longitude"],
        "daily": "temperature_2m_max,temperature_2m_min,precipitation_probability_max",
        "forecast_days": 3,
        "timezone": "auto",
    },
    timeout=10,
)
forecast.raise_for_status()

daily = forecast.json()["daily"]

print(f"\n3-day forecast for {place['name']}, {place['country']}")

for i in range(len(daily["time"])):
    date = daily["time"][i]
    low = daily["temperature_2m_min"][i]
    high = daily["temperature_2m_max"][i]
    rain = daily["precipitation_probability_max"][i]
    print(f"{date}: {low} to {high}°C, {rain}% chance of rain")