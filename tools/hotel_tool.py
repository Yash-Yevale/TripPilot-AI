import json
from pathlib import Path

from langchain_core.tools import tool


DATA_FILE = Path(__file__).parent.parent / "data" / "hotels.json"


def load_hotels():
    """Load hotel data from the JSON dataset."""

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    except FileNotFoundError:
        raise FileNotFoundError(
            f"Hotel dataset not found at: {DATA_FILE}"
        )

    except json.JSONDecodeError:
        raise ValueError("hotels.json contains invalid JSON.")


@tool
def search_hotels(
    city,
    max_price=None,
    min_stars=None,
    preference="highest_rated"
):
    """
    Search and recommend hotels in a city.

    Use this tool when the user needs hotel recommendations
    for a trip.

    Args:
        city: Destination city.
        max_price: Maximum price per night.
        min_stars: Minimum hotel star category.
        preference: 'highest_rated' or 'cheapest'.

    Returns:
        A dictionary containing matching hotel information.
    """

    hotels = load_hotels()

    city = city.strip().lower()
    preference = preference.strip().lower()

    matching_hotels = [
        hotel
        for hotel in hotels
        if hotel["city"].strip().lower() == city
    ]

    if max_price is not None:
        matching_hotels = [
            hotel
            for hotel in matching_hotels
            if hotel["price_per_night"] <= float(max_price)
        ]

    if min_stars is not None:
        matching_hotels = [
            hotel
            for hotel in matching_hotels
            if hotel["stars"] >= float(min_stars)
        ]

    if not matching_hotels:
        return {
            "status": "not_found",
            "message": (
                f"No hotels found in {city.title()} "
                "matching the given criteria."
            ),
            "hotels": []
        }

    if preference == "cheapest":
        matching_hotels.sort(
            key=lambda hotel: hotel["price_per_night"]
        )

    else:
        matching_hotels.sort(
            key=lambda hotel: hotel["stars"],
            reverse=True
        )

    return {
        "status": "success",
        "city": city.title(),
        "preference": preference,
        "hotels": matching_hotels
    }


if __name__ == "__main__":

    result = search_hotels.invoke({
        "city": "Goa",
        "max_price": 5000,
        "min_stars": 4,
        "preference": "highest_rated"
    })

    print(json.dumps(result, indent=4))