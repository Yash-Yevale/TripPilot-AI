import requests

from langchain_core.tools import tool


GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"


def get_coordinates(city):
    """Find latitude and longitude for a city using Open-Meteo."""

    params = {
        "name": city,
        "count": 1,
        "language": "en",
        "format": "json"
    }

    response = requests.get(
        GEOCODING_URL,
        params=params,
        timeout=10
    )

    response.raise_for_status()

    data = response.json()

    if not data.get("results"):
        return None

    location = data["results"][0]

    return {
        "name": location["name"],
        "latitude": location["latitude"],
        "longitude": location["longitude"]
    }


@tool
def get_weather(city, start_date, end_date):
    """
    Get weather information for a destination.

    Use this tool when the user needs weather information
    for their travel dates.

    Args:
        city: Destination city.
        start_date: Trip start date in YYYY-MM-DD format.
        end_date: Trip end date in YYYY-MM-DD format.

    Returns:
        A dictionary containing daily weather information.
    """

    try:
        location = get_coordinates(city)

        if location is None:
            return {
                "status": "not_found",
                "message": (
                    f"Could not find weather location "
                    f"for {city}."
                ),
                "weather": []
            }

        params = {
            "latitude": location["latitude"],
            "longitude": location["longitude"],
            "daily": (
                "temperature_2m_max,"
                "temperature_2m_min,"
                "precipitation_probability_max,"
                "weather_code"
            ),
            "timezone": "auto",
            "start_date": start_date,
            "end_date": end_date
        }

        response = requests.get(
            WEATHER_URL,
            params=params,
            timeout=10
        )

        response.raise_for_status()

        data = response.json()

        daily = data.get("daily")

        if not daily:
            return {
                "status": "not_found",
                "message": (
                    "Weather data was not available "
                    "for the requested dates."
                ),
                "weather": []
            }

        weather = []

        for index, date in enumerate(daily["time"]):
            weather.append({
                "date": date,
                "temperature_max": daily[
                    "temperature_2m_max"
                ][index],
                "temperature_min": daily[
                    "temperature_2m_min"
                ][index],
                "precipitation_probability": daily[
                    "precipitation_probability_max"
                ][index],
                "weather_code": daily[
                    "weather_code"
                ][index]
            })

        return {
            "status": "success",
            "city": location["name"],
            "start_date": start_date,
            "end_date": end_date,
            "weather": weather
        }

    except requests.RequestException as error:
        return {
            "status": "error",
            "message": (
                f"Weather service request failed: {error}"
            ),
            "weather": []
        }


if __name__ == "__main__":

    result = get_weather.invoke({
        "city": "Goa",
        "start_date": "2026-09-05",
        "end_date": "2026-09-07"
    })

    print(result)