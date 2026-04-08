import requests
from dotenv import load_dotenv
import os
load_dotenv()
API_KEY = os.getenv("OPENWEATHER_API_KEY")
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

def get_weather(city):
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }
    response = requests.get(BASE_URL, params=params)
    if response.status_code==200:
        data = response.json()
        return{
            "city": data["name"],
            "country": data["sys"]["country"],
            "temperature": data["main"]["temp"],
            "feels_like": data["main"]["feels_like"],
            "humidity": data["main"]["humidity"],
            "description": data["weather"][0]["description"],
            "wind_speed": data["wind"]["speed"]

        }
    else:
        print(f"Error {response.status_code}: Could not fetch the data")
        return None
def display_weather(weather):
    print("\n" + "=" * 40)
    print(f"  Weather in {weather['city']}, {weather['country']}")
    print("=" * 40)
    print(f"  Condition   : {weather['description'].title()}")
    print(f"  Temperature : {weather['temperature']}°C  (feels like {weather['feels_like']}°C)")
    print(f"  Humidity    : {weather['humidity']}%")
    print(f"  Wind Speed  : {weather['wind_speed']} m/s")
    print("=" * 40 + "\n")
            

def main():
    print("Welcome to Weather checker")
    city = input("Enter the city name: ")
    weather = get_weather(city)
    if weather:
        display_weather(weather)
    else:
        print(f"Could not find weather for '{city}'. Check the spelling.")

if __name__ == "__main__":
    main()