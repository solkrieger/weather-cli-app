from unittest.mock import patch, MagicMock
import project


# Test 1: Test get_units() with mocked user input
def test_get_units():
    with patch("builtins.input", return_value="C"):
        units, symbol = project.get_units()
        assert units == "metric"
        assert symbol == "°C"


# Test 2: Test get_weather() with mocked API response
def test_get_weather():
    mock_api_response = {
        "name": "Paris",
        "main": {"temp": 25, "feels_like": 26, "humidity": 50},
        "weather": [{"description": "sunny"}],
        "wind": {"speed": 3}
    }

    with patch("project.requests.get") as mock_get:
        mock_get.return_value.status_code = 200
        mock_get.return_value.json.return_value = mock_api_response

        data = project.get_weather("Paris", "metric")
        assert data["city"] == "Paris"
        assert data["temp"] == 25
        assert data["weather"] == "Sunny"


# Test 3: Test get_city() with valid city input and API confirmation
def test_get_city():
    with patch("builtins.input", return_value="Rome"):
        with patch("project.requests.get") as mock_get:
            mock_response = MagicMock()
            mock_response.status_code = 200
            mock_get.return_value = mock_response

            city = project.get_city()
            assert city == "Rome"
