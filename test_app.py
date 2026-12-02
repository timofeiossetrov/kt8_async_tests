import os
import pytest
import allure
from dotenv import load_dotenv
from app import get_json

load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

# Город и координаты для тестов
CITY = "Nizhny Novgorod"
CITY_NAME = "Nizhny Novgorod"   # при необходимости замените на фактическое name из ответа API
LAT = 56.3269
LON = 44.0059


@allure.feature("JSON response")
@allure.story("Weather API")
@allure.title("Test get_json with weather API")
@allure.description(
    "Checks that get_json returns a correct JSON response from OpenWeatherMap "
    "for Nizhny Novgorod: status 200, city name, and main weather block present."
)
@allure.severity(allure.severity_level.NORMAL)
@allure.tag("json", "api", "weather")
@pytest.mark.asyncio
async def test_get_json_weather():
    url = f"{BASE_URL}?q={CITY}&appid={API_KEY}&units=metric"
    result = await get_json(url)

    assert result is not None, "API returned None (check API key / activation)"
    assert result["cod"] == 200
    assert result["name"] == CITY_NAME
    assert "main" in result
    assert "temp" in result["main"]
    assert "weather" in result and isinstance(result["weather"], list)

    # Проверяем, что код погоды есть и относится к группе 800–804
    weather_id = result["weather"][0]["id"]
    assert isinstance(weather_id, int)
    assert 800 <= weather_id <= 804


@allure.feature("JSON response")
@allure.story("Weather API")
@allure.title("Test get_json with weather API by coordinates")
@allure.description(
    "Checks get_json with lat/lon params returns valid JSON for Nizhny Novgorod."
)
@allure.severity(allure.severity_level.NORMAL)
@allure.tag("json", "api", "weather", "geo")
@pytest.mark.asyncio
async def test_get_json_weather_by_coords():
    url = f"{BASE_URL}?lat={LAT}&lon={LON}&appid={API_KEY}&units=metric"
    result = await get_json(url)

    assert result is not None
    assert result["cod"] == 200
    assert result["name"] == CITY_NAME
    assert "coord" in result
    assert result["coord"]["lat"] == pytest.approx(LAT, abs=0.1)
    assert result["coord"]["lon"] == pytest.approx(LON, abs=0.1)


@allure.feature("Error handling")
@allure.story("Weather API")
@allure.title("Test get_json with invalid API key returns None")
@allure.description("Checks that get_json returns None when API key is invalid (HTTP 401).")
@allure.severity(allure.severity_level.MINOR)
@allure.tag("json", "api", "weather", "negative")
@pytest.mark.asyncio
async def test_get_json_weather_invalid_key():
    url = f"{BASE_URL}?q={CITY}&appid=INVALID_KEY"
    result = await get_json(url)
    assert result is None


@allure.feature("Error handling")
@allure.story("Weather API")
@allure.title("Test get_json with unknown city returns None")
@allure.description("Checks that get_json returns None when city is not found (HTTP 404).")
@allure.severity(allure.severity_level.MINOR)
@allure.tag("json", "api", "weather", "negative")
@pytest.mark.asyncio
async def test_get_json_weather_unknown_city():
    url = f"{BASE_URL}?q=NoSuchCityXYZ123&appid={API_KEY}"
    result = await get_json(url)
    assert result is None