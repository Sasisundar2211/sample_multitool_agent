"""Deterministic tools used by the Weather & Time ADK agent."""

from __future__ import annotations

import datetime
from zoneinfo import ZoneInfo

CITY_TIMEZONES = {
    "new york": "America/New_York",
    "london": "Europe/London",
    "tokyo": "Asia/Tokyo",
    "mumbai": "Asia/Kolkata",
    "san francisco": "America/Los_Angeles",
}


def get_weather(city: str) -> dict[str, str]:
    """Return a deterministic demo weather response for supported cities."""
    normalized = city.strip().lower()
    if normalized not in CITY_TIMEZONES:
        return {"status": "error", "error_message": f"Weather information for '{city}' is not available."}
    return {"status": "success", "report": f"Demo weather for {city.title()}: sunny, 25 °C (77 °F)."}


def get_current_time(city: str) -> dict[str, str]:
    """Return the current local time for a supported city."""
    normalized = city.strip().lower()
    timezone = CITY_TIMEZONES.get(normalized)
    if timezone is None:
        return {"status": "error", "error_message": f"Timezone information for '{city}' is not available."}
    now = datetime.datetime.now(ZoneInfo(timezone))
    return {"status": "success", "report": f"The current time in {city.title()} is {now:%Y-%m-%d %H:%M:%S %Z%z}."}
