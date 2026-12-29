import os

import requests
from dotenv import load_dotenv

load_dotenv()                          # reads the .env file
key = os.getenv("WEATHER_API_KEY")     # None if it's missing

if not key:
    raise SystemExit("No key found. Check your .env file.")

response = requests.get(
    "https://api.openweathermap.org/data/2.5/weather",
    params={"q": "Pune", "appid": key, "units": "metric"},
    timeout=10,
)

if response.status_code == 401:
    raise SystemExit("The API rejected your key. Check it in .env.")
response.raise_for_status()

data = response.json()
print(f"Pune: {data['main']['temp']}°C, {data['weather'][0]['description']}")
# print(response.json())
#this is a test comment
