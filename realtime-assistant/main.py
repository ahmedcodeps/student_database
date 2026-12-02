import os
import re
import requests

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.tools import tool
from langchain_core.messages import HumanMessage, ToolMessage

load_dotenv()

# Check API key
if not os.getenv("OPENAI_API_KEY"):
    print("Error: Add your API key to the .env file.")
    exit()

# Connect to the AI model
model = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)


# TOOL 1: WEATHER
@tool
def get_weather(city: str):
    """Get the current weather for a city."""

    try:
        # Find the city coordinates
        location_url = "https://geocoding-api.open-meteo.com/v1/search"

        location_response = requests.get(
            location_url,
            params={"name": city, "count": 1},
            timeout=10
        )

        location_response.raise_for_status()
        locations = location_response.json().get("results", [])

        if not locations:
            return "Error: City not found."

        latitude = locations[0]["latitude"]
        longitude = locations[0]["longitude"]
        city_name = locations[0]["name"]

        # Get current weather
        weather_url = "https://api.open-meteo.com/v1/forecast"

        weather_response = requests.get(
            weather_url,
            params={
                "latitude": latitude,
                "longitude": longitude,
                "current": "temperature_2m,relative_humidity_2m,wind_speed_10m",
                "timezone": "auto"
            },
            timeout=10
        )

        weather_response.raise_for_status()
        weather = weather_response.json()["current"]

        return (
            f"Weather in {city_name}: "
            f"{weather['temperature_2m']}°C, "
            f"humidity {weather['relative_humidity_2m']}%, "
            f"wind speed {weather['wind_speed_10m']} km/h."
        )

    except requests.Timeout:
        return "Error: Weather request timed out."

    except requests.RequestException:
        return "Error: Weather service is unavailable."

    except (KeyError, ValueError):
        return "Error: Invalid weather response."


# TOOL 2: CURRENCY
@tool
def convert_currency(amount: float, base: str, target: str):
    """Convert an amount between two currencies using current exchange rates."""

    base = base.upper()
    target = target.upper()

    # Validate inputs
    if amount <= 0:
        return "Error: Amount must be greater than zero."

    if not re.fullmatch(r"[A-Z]{3}", base):
        return "Error: Invalid base currency."

    if not re.fullmatch(r"[A-Z]{3}", target):
        return "Error: Invalid target currency."

    try:
        url = "https://api.frankfurter.dev/v1/latest"

        response = requests.get(
            url,
            params={"base": base, "symbols": target},
            timeout=10
        )

        response.raise_for_status()
        data = response.json()

        rate = data["rates"][target]
        converted = amount * rate

        return (
            f"{amount} {base} = {converted:.2f} {target}. "
            f"Exchange rate: 1 {base} = {rate} {target}. "
            f"Rate date: {data['date']}."
        )

    except requests.Timeout:
        return "Error: Currency request timed out."

    except requests.RequestException:
        return "Error: Currency service is unavailable."

    except (KeyError, ValueError):
        return "Error: Invalid currency or API response."


# Give the AI access to both tools
tools = [get_weather, convert_currency]
ai = model.bind_tools(tools)

print("Real-Time Information Assistant")
print("Ask about weather or currency.")
print("Type 'exit' to stop.\n")


while True:
    question = input("You: ").strip()

    if not question:
        print("Please enter a question.\n")
        continue

    if question.lower() == "exit":
        print("Goodbye!")
        break

    try:
        # Let the AI choose a tool
        response = ai.invoke(question)

        if not response.tool_calls:
            print("\nAssistant:", response.content, "\n")
            continue

        # Run the selected tools
        messages = [HumanMessage(content=question), response]

        for call in response.tool_calls:
            selected_tool = next(
                tool for tool in tools
                if tool.name == call["name"]
            )

            result = selected_tool.invoke(call["args"])

            messages.append(
                ToolMessage(
                    content=str(result),
                    tool_call_id=call["id"]
                )
            )

        # Ask the AI to explain the API result
        final_answer = model.invoke(messages)

        print("\nAssistant:", final_answer.content, "\n")

    except Exception as error:
        print("Error: Could not process the request.")
        print("Details:", error, "\n")