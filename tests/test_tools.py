from multi_tool_agent.tools import get_current_time, get_weather


def test_supported_city_tools_return_success():
    assert get_weather("Tokyo")["status"] == "success"
    assert get_current_time("London")["status"] == "success"


def test_unsupported_city_returns_actionable_error():
    assert get_weather("Atlantis")["status"] == "error"
    assert get_current_time("Atlantis")["status"] == "error"
