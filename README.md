# 🌤️ CLI Weather App

This is a command-line weather application built with Python. It allows users to enter the name of a city reademe and choose whether they want the temperature displayed in Celsius or Fahrenheit. The app fetches real-time weather data from the OpenWeatherMap API and displays it in a clean, tabular format using the `tabulate` library.

## ✅ Features

- Get live weather updates by city name
- Choose between Celsius (°C) or Fahrenheit (°F)
- Displays temperature, feels-like temperature, humidity, wind speed, and a weather summary
- Uses the OpenWeatherMap API
- Clean output with `tabulate`
- Handles invalid cities and network errors gracefully
- Unit tests included with `pytest` and `unittest.mock`

## 🛠️ Requirements

- Python 3.6 or higher
- `requests`
- `tabulate`
- `pytest` (for testing)

You can install all dependencies using:

```
pip install -r requirements.txt
```

### Sample `requirements.txt`:

```
requests
tabulate
pytest
```

## 🚀 Setup Instructions

1. Get an API key from [https://openweathermap.org/api].
2. Open the Python script and replace the placeholder API key:

```python
API_KEY = "your_actual_api_key_here"
```

3. Run the application:

```
python project.py
```

## 💡 How It Works

- The program prompts the user to enter a city name.
- It then asks the user to choose temperature units (C or F).
- It makes a request to the OpenWeatherMap API using the selected city and unit.
- The weather data is parsed and displayed in a formatted table.

### Example Output:

```
+----------------------+-----------+
| Parameter            | Value     |
+----------------------+-----------+
| City                 | Tokyo     |
| Temperature (°C)     | 28.5      |
| Feels Like (°C)      | 29.1      |
| Humidity (%)         | 70        |
| Weather              | Clear     |
| Wind Speed (mph)     | 5.2       |
+----------------------+-----------+
```

## 🧪 Testing

This project includes simple unit tests using `pytest`. The tests cover:

- `get_units()` – ensuring correct unit selection from user input
- `get_weather()` – testing weather data parsing with mocked API response
- `get_city()` – validating city input and API status handling

To run tests:

```
pytest test_project.py
```

Mocks are used to avoid real API calls during testing.

## 📁 Project Structure

```
project.py         # Main app logic
test_project.py    # Pytest-based unit tests
requirements.txt       # Project dependencies
README.md              # This documentation
```

## Environment Variable Setup

Set your API key before running:

Windows:
set OPENWEATHER_API_KEY=your_key_here

Mac/Linux:
export OPENWEATHER_API_KEY=your_key_here

## 🙋‍♂️ Author

Developed by Israel Krieger. Feel free to fork, contribute, or report issues on GitHub.
