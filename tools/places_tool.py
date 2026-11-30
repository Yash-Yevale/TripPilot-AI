import json
from pathlib import Path

from langchain_core.tools import tool


DATA_FILE = Path(__file__).parent.parent / "data" / "places.json"


def load_places():
    """Load places data from the JSON dataset."""

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    except FileNotFoundError:
        raise FileNotFoundError(
            f"Places dataset not found at: {DATA_FILE}"
        )

    except json.JSONDecodeError:
        raise ValueError("places.json contains invalid JSON.")


@tool
def search_places(
    city,
    place_type=None,
    min_rating=None
):
    """
    Discover places to visit in a city.

    Use this tool when the user wants sightseeing,
    attractions, restaurants, activities, or other
    places to visit during a trip.

    Args:
        city: Destination city.
        place_type: Optional type of place such as beach,
            restaurant, museum, temple, attraction, etc.
        min_rating: Optional minimum rating.

    Returns:
        A dictionary containing matching places ranked
        by rating.
    """

    places = load_places()

    city = city.strip().lower()

    matching_places = [
        place
        for place in places
        if place["city"].strip().lower() == city
    ]

    if place_type is not None:
        place_type = place_type.strip().lower()

        matching_places = [
            place
            for place in matching_places
            if place["type"].strip().lower() == place_type
        ]

    if min_rating is not None:
        matching_places = [
            place
            for place in matching_places
            if place["rating"] >= float(min_rating)
        ]

    if not matching_places:
        return {
            "status": "not_found",
            "message": (
                f"No places found in {city.title()} "
                "matching the given criteria."
            ),
            "places": []
        }

    matching_places.sort(
        key=lambda place: place["rating"],
        reverse=True
    )

    return {
        "status": "success",
        "city": city.title(),
        "place_type": place_type if place_type else "all",
        "places": matching_places
    }


if __name__ == "__main__":

    result = search_places.invoke({
        "city": "Goa",
        "place_type": "beach",
        "min_rating": 4.0
    })

    print(json.dumps(result, indent=4))