import requests


def get_weather(lat, lon):
    """Get the current weather from the Open-Meteo API (no API key needed)."""
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": lat,
        "longitude": lon,
        "current": "temperature_2m,relative_humidity_2m,wind_speed_10m",
    }
    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()
    return response.json()["current"]


def main():
    try:
        lat = float(input("Enter latitude: "))
        lon = float(input("Enter longitude: "))
        weather = get_weather(lat, lon)

        print("Current Weather Details")
        print("Temperature:", weather["temperature_2m"], "°C")
        print("Humidity:", weather["relative_humidity_2m"], "%")
        print("Wind Speed:", weather["wind_speed_10m"], "km/h")

    except ValueError:
        print("Please enter a valid number.")
    except requests.exceptions.RequestException as error:
        print("Could not get the weather. Check your internet or the values.")
        print(error)


main()
