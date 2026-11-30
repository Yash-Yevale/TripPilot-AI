import json
import os

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent

from tools.flight_tool import search_flights
from tools.hotel_tool import search_hotels
from tools.places_tool import search_places
from tools.weather_tool import get_weather
from tools.budget_tool import calculate_budget


load_dotenv()


def create_travel_agent():
    """Create and configure the AI travel agent."""

    api_key = os.getenv("GOOGLE_API_KEY")

    if not api_key:
        raise ValueError(
            "GOOGLE_API_KEY is not set. "
            "Please add it to the .env file."
        )

    llm = ChatGoogleGenerativeAI(
        model="gemini-3.5-flash",
        temperature=0
    )

    tools = [
        search_flights,
        search_hotels,
        search_places,
        get_weather,
        calculate_budget
    ]

    system_prompt = """
You are an intelligent AI Travel Planning Assistant.

Your job is to create practical, budget-aware travel plans
using the available tools.

You have access to five tools:

1. Flight Search Tool
   - Finds flights between cities.
   - Can prioritize cheapest or fastest flights.

2. Hotel Recommendation Tool
   - Finds hotels in the destination.
   - Can filter hotels according to the available options.

3. Places Discovery Tool
   - Finds places to visit.
   - Can filter places according to the available options.

4. Weather Tool
   - Gets weather information for the destination
     and travel dates.

5. Budget Tool
   - Calculates the estimated total trip cost.

IMPORTANT RULES:

- Use the tools whenever their information is required.
- Do not invent flight, hotel, place, or weather data.
- Prefer budget-friendly options when the user mentions a budget.
- Consider hotel quality and price together.
- Use weather information when creating the itinerary.
- Create a clear day-wise itinerary.
- Explain why important choices were made.
- Include flight information.
- Include hotel information.
- Include recommended places and activities.
- Include weather information.
- Include the estimated budget.
- Clearly distinguish estimated information from dataset information.
- If information is unavailable, clearly say so.
- Never claim that the dataset flights or hotels are real-time
  bookable inventory.

When the user provides a travel request, determine which
tools are necessary and call them to gather the required
information before producing the final travel plan.

The final response should be easy for a traveler to understand
and should contain:

1. Trip Overview
2. Flight Recommendation
3. Hotel Recommendation
4. Weather
5. Day-wise Itinerary
6. Budget Breakdown
7. Why These Options Were Selected
"""


    agent = create_agent(
        model=llm,
        tools=tools,
        system_prompt=system_prompt
    )

    return agent


def run_travel_agent(user_request):
    """Run the travel agent with a user's travel request."""

    agent = create_travel_agent()

    result = agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": user_request
                }
            ]
        }
    )

    return result


if __name__ == "__main__":

    request = """
Plan a 3-day trip from Mumbai to Goa.

There are 2 travelers.

I want:
- the cheapest flight,
- a good budget-friendly hotel,
- places to visit,
- weather information,
- a day-wise itinerary,
- and an estimated total budget.

Please explain why you selected the flight,
hotel and activities.
"""

    result = run_travel_agent(request)

    print("\n" + "=" * 70)
    print("AI TRAVEL AGENT RESULT")
    print("=" * 70)

    if "messages" in result:

        final_message = result["messages"][-1]

        print("\nFINAL TRAVEL PLAN:\n")

        if hasattr(final_message, "content"):
            print(final_message.content)
        else:
            print(final_message)

    else:
        print(
            json.dumps(
                result,
                indent=4,
                default=str
            )
        )