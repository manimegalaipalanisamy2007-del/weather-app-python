import requests

def get_weather(city):

    print("\nSearching city...")

    try:
        url = "https://geocoding-api.open-meteo.com/v1/search"

        response = requests.get(url, params={
            "name": city,
            "count": 1
        }, timeout=15)

        data = response.json()

        if not data.get("results"):
            print("City not found!")
            return

        location = data["results"][0]

        lat = location["latitude"]
        lon = location["longitude"]

        print("\nCity:", location["name"])

        weather_url = "https://api.open-meteo.com/v1/forecast"

        response = requests.get(weather_url, params={
            "latitude": lat,
            "longitude": lon,
            "current": "temperature_2m,relative_humidity_2m,weather_code,wind_speed_10m",
            "daily": "weather_code,temperature_2m_max,temperature_2m_min",
            "forecast_days": 5,
            "timezone": "auto"
        }, timeout=15)

        weather = response.json()

        current = weather["current"]

        print("\n========== LIVE WEATHER ==========")

        print("Temperature:",
              current["temperature_2m"], "°C")

        print("Humidity:",
              current["relative_humidity_2m"], "%")

        print("Wind Speed:",
              current["wind_speed_10m"], "km/h")

        print("\n========== 5 DAY FORECAST ==========")

        daily = weather["daily"]

        for i in range(5):

            print("\nDate:", daily["time"][i])

            print("Max Temperature:",
                  daily["temperature_2m_max"][i], "°C")

            print("Min Temperature:",
                  daily["temperature_2m_min"][i], "°C")

    except requests.exceptions.RequestException:
        print("Internet connection error!")

    except Exception as e:
        print("Error:", e)


while True:

    city = input("\nEnter City Name (exit to stop): ")

    if city.lower() == "exit":
        print("Thank you!")
        break

    if city.strip():
        get_weather(city)
    else:
        print("Enter a valid city name!")