import os
import requests  # For API requests
from dotenv import load_dotenv
from tabulate import tabulate  # For table formatting


load_dotenv()
API_KEY = os.getenv("OPENWEATHER_API_KEY")
BASE_URL = "https://api.openweathermap.org/data/2.5/weather?"  # the  API  for weather data

if not API_KEY:
    raise ValueError("API key not set. Please set OPENWEATHER_API_KEY environment variable.")

def main():

    # Get user input for city and unit, fetch weather, and display it
    location = get_city()
    units, symbol = get_units()
    weather = get_weather(location, units)
    print_weather(weather, symbol)


def get_city():

    # Prompt user for valid city name, check via API
    while True:

        loc = input("ENTER CITY NAME: ").strip()

        if not loc:
            print("City name cannot be empty.")
            continue

        try:
            url = f"{BASE_URL}q={loc}&appid={API_KEY}"
            response = requests.get(url)

        except requests.exceptions.RequestException as error:
            print(f"Network error: {error}")
            break

        if response.status_code == 200:
            return loc

        elif response.status_code == 404:
            print("City not found. Please enter again.")
            continue

        else:
            print(f"Unexpected error: {response.status_code}")
            break


def get_units():

    # Ask user for temperatures units
    while True:

        unit = input("Choose units - Enter C for Celsius  or F for Fahrenheit: ").strip().upper()
        if unit in ["C", "F"]:
            return ["metric", "°C"] if unit == "C" else ["imperial", "°F"]


def get_weather(city, units):

    # Call API and return weather data by units
    url = f"{BASE_URL}q={city}&appid={API_KEY}&units={units}"
    response = requests.get(url)
    response.raise_for_status()  # raises for 400s/500s
    data = response.json()
    return {
        "city": data["name"],
        "temp": data["main"]["temp"],
        "feels_like": data["main"]["feels_like"],
        "humidity": data["main"]["humidity"],
        "weather": data["weather"][0]["description"].title(),
        "wind_speed": data["wind"]["speed"]
    }


def print_weather(weather, symbol):

    # Display weather info as table
    table = [
        ["City", weather["city"]],
        [f"Temperature ({symbol})", weather["temp"]],
        [f"Feels Like ({symbol})", weather["feels_like"]],
        ["Humidity (%)", weather["humidity"]],
        ["Weather", weather["weather"]],
        ["Wind Speed (mph)", weather["wind_speed"]]
    ]
    print(tabulate(table, headers=["Parameter", "Value"], tablefmt="grid"))


if __name__ == "__main__":
    main()
