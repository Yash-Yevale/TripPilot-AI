import json
from datetime import datetime
from pathlib import Path

from langchain_core.tools import tool


DATA_FILE = Path(__file__).parent.parent / "data" / "flights.json"


def load_flights():
    """Load flight data from the JSON dataset."""

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    except FileNotFoundError:
        raise FileNotFoundError(
            f"Flight dataset not found at: {DATA_FILE}"
        )

    except json.JSONDecodeError:
        raise ValueError("flights.json contains invalid JSON.")


def get_duration_minutes(flight):
    """Calculate the flight duration in minutes."""

    departure = datetime.fromisoformat(
        flight["departure_time"]
    )

    arrival = datetime.fromisoformat(
        flight["arrival_time"]
    )

    duration = arrival - departure

    return int(duration.total_seconds() / 60)


@tool
def search_flights(source, destination, preference="cheapest"):
    """
    Search available flights between a source and destination.

    Use this tool when the user needs flight options for a trip.
    The tool can find the cheapest or fastest available flight.

    Args:
        source: Departure city.
        destination: Arrival city.
        preference: Flight preference, either 'cheapest' or 'fastest'.

    Returns:
        A dictionary containing matching flight information.
    """

    flights = load_flights()

    source = source.strip().lower()
    destination = destination.strip().lower()
    preference = preference.strip().lower()

    matching_flights = [
        flight
        for flight in flights
        if flight["from"].strip().lower() == source
        and flight["to"].strip().lower() == destination
    ]

    if not matching_flights:
        return {
            "status": "not_found",
            "message": (
                f"No flights found from {source.title()} "
                f"to {destination.title()}."
            ),
            "flights": []
        }

    if preference == "fastest":
        matching_flights.sort(
            key=get_duration_minutes
        )

    else:
        matching_flights.sort(
            key=lambda flight: flight["price"]
        )

    return {
        "status": "success",
        "source": source.title(),
        "destination": destination.title(),
        "preference": preference,
        "flights": matching_flights
    }


if __name__ == "__main__":

    result = search_flights.invoke({
        "source": "Mumbai",
        "destination": "Goa",
        "preference": "cheapest"
    })

    print(json.dumps(result, indent=4))