from langchain_core.tools import tool


@tool
def calculate_budget(
    flight_cost,
    hotel_price_per_night,
    nights,
    travelers=1,
    daily_food_cost=500,
    daily_activity_cost=500
):
    """
    Estimate the total cost of a trip.

    The estimate includes flights, hotel accommodation,
    food, and activities.

    Args:
        flight_cost: Flight cost per traveler.
        hotel_price_per_night: Hotel price per night.
        nights: Number of nights.
        travelers: Number of travelers.
        daily_food_cost: Estimated food cost per traveler per day.
        daily_activity_cost: Estimated activity cost per traveler per day.

    Returns:
        A dictionary containing the complete budget breakdown.
    """

    flight_cost = float(flight_cost)
    hotel_price_per_night = float(hotel_price_per_night)
    nights = int(nights)
    travelers = int(travelers)
    daily_food_cost = float(daily_food_cost)
    daily_activity_cost = float(daily_activity_cost)

    total_flight_cost = flight_cost * travelers

    total_hotel_cost = hotel_price_per_night * nights

    total_food_cost = (
        daily_food_cost
        * travelers
        * (nights + 1)
    )

    total_activity_cost = (
        daily_activity_cost
        * travelers
        * (nights + 1)
    )

    total_cost = (
        total_flight_cost
        + total_hotel_cost
        + total_food_cost
        + total_activity_cost
    )

    cost_per_traveler = total_cost / travelers

    return {
        "status": "success",
        "travelers": travelers,
        "nights": nights,
        "breakdown": {
            "flights": round(total_flight_cost, 2),
            "hotel": round(total_hotel_cost, 2),
            "food": round(total_food_cost, 2),
            "activities": round(total_activity_cost, 2)
        },
        "total_cost": round(total_cost, 2),
        "cost_per_traveler": round(cost_per_traveler, 2)
    }


if __name__ == "__main__":

    result = calculate_budget.invoke({
        "flight_cost": 3304,
        "hotel_price_per_night": 1232,
        "nights": 3,
        "travelers": 2,
        "daily_food_cost": 500,
        "daily_activity_cost": 500
    })

    print(result)