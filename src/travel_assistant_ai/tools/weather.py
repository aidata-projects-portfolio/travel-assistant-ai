from langchain.tools import tool
from travel_assistant_ai.clients.open_meteo import (
    get_coordinates,
    get_forecast,
)


@tool
def get_weather(city: str) -> dict:
    """Get the weather forecast for a given city."""
    latitude, longitude = get_coordinates(city)
    return get_forecast(latitude, longitude)
