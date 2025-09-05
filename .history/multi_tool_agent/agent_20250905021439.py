import datetime
import os
from zoneinfo import ZoneInfo
from google.adk.agents import Agent

# Mock google_search function to simulate a search tool.
# In a real application, you would replace this with a call to an actual API.
def google_search(query: str) -> dict:
    """Simulates a Google Search API call based on the query."""
    lower_query = query.lower()
    
    # Simulate weather results
    if "current weather in" in lower_query:
        if "new york" in lower_query:
            return {
                "results": [
                    {"snippet": "The weather in New York is 70°F and partly cloudy. The wind is blowing at 5 mph from the west."}
                ]
            }
        elif "london" in lower_query:
            return {
                "results": [
                    {"snippet": "The weather in London is 15°C and rainy. A thunderstorm is expected later today."}
                ]
            }
        else:
            return {"results": []} # No results for other cities

    # Simulate time results
    elif "current time in" in lower_query:
        if "new york" in lower_query:
            # Get the current time in New York
            tz = ZoneInfo("America/New_York")
            now = datetime.datetime.now(tz)
            return {
                "results": [
                    {"snippet": f"{now.strftime('%A, %B %d, %Y, %I:%M %p')} EST"}
                ]
            }
        elif "london" in lower_query:
            # Get the current time in London
            tz = ZoneInfo("Europe/London")
            now = datetime.datetime.now(tz)
            return {
                "results": [
                    {"snippet": f"{now.strftime('%A, %B %d, %Y, %I:%M %p')} BST"}
                ]
            }
        else:
            return {"results": []} # No results for other cities

    return {"results": []}


def get_weather(city: str) -> dict:
    """Retrieves the current weather report for a specified city using a search tool."""
    try:
        query = f"current weather in {city}"
        search_results = google_search(query)
        
        if search_results and search_results.get('results'):
            snippet = search_results['results'][0]['snippet']
            report = f"The current weather in {city} is: {snippet}"
            return {"status": "success", "report": report}
        else:
            return {
                "status": "error",
                "error_message": f"Could not find weather information for '{city}'.",
            }
    except Exception as e:
        return {
            "status": "error",
            "error_message": f"An error occurred while fetching weather for '{city}': {str(e)}",
        }

def get_current_time(city: str) -> dict:
    """Returns the current time in a specified city using a search tool."""
    try:
        query = f"current time in {city}"
        search_results = google_search(query)
        
        if search_results and search_results.get('results'):
            snippet = search_results['results'][0]['snippet']
            report = f"The current time in {city} is: {snippet}"
            return {"status": "success", "report": report}
        else:
            return {
                "status": "error",
                "error_message": f"Could not find time information for '{city}'.",
            }
    except Exception as e:
        return {
            "status": "error",
            "error_message": f"An error occurred while fetching the time for '{city}': {str(e)}",
        }

root_agent = Agent(
    name="weather_time_agent",
    model="gemini-2.0-flash",
    description="Agent to answer questions about the time and weather in a city.",
    instruction="You are a helpful agent who can answer user questions about the time and weather in a city.",
    tools=[get_weather, get_current_time],
)
