import requests
import json

url = "https://wttr.in/Dhaka?format=j1"

try:
    res = requests.get(url)
    res.raise_for_status()

    data = json.loads(res.text)

    current = data["current_condition"][0]

    city = data["nearest_area"][0]["areaName"][0]["value"]
    temperature = current["temp_C"]
    weather = current["weatherDesc"][0]["value"]
    humidity = current["humidity"]
    wind_speed = current["windspeedKmph"]

    print("Weather Information\n")
    print(f"City: {city}")
    print(f"Temperature: {temperature}°C")
    print(f"Weather: {weather}")
    print(f"Humidity: {humidity}%")
    print(f"Wind Speed: {wind_speed} km/h")

except requests.exceptions.RequestException as e:
    print("Could not get weather data.")
    print(e)