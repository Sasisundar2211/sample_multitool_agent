# 🌦️ Weather & Time Agent

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Google ADK](https://img.shields.io/badge/Google-ADK-green)
![Status](https://img.shields.io/badge/Status-Active-success)

> **Project status:** reproducible learning project. Weather responses are deterministic demo data; time responses use IANA time zones. Supported cities: New York, London, Tokyo, Mumbai, and San Francisco.

A multi-tool learning agent built with **Google's Agent Development Kit (ADK)**. It routes weather and time questions to focused tools: weather uses deterministic demo fixtures, while time uses IANA time zones for supported cities. The project demonstrates LLM-driven tool routing without claiming a live weather data integration.

## ✨ Features

- **Query Weather**: Get instant weather reports (currently simulated for demo purposes).
- **Check Time**: Retrieve accurate local time for specific time zones.
- **Intelligent Routing**: The agent automatically decides which tool to use based on your natural language query.
- **Powered by Gemini**: Utilizes the `gemini-2.0-flash` model for high-speed, accurate reasoning.

## 🚀 Getting Started

Follow these instructions to get your agent up and running.

### Prerequisites

- **Python 3.10+** installed on your machine.
- A **Google Cloud Project** with Vertex AI enabled (or a valid API key).
- **Google ADK** installed.

### 🛠️ Installation

1.  **Clone the repository** (if applicable) or navigate to your project directory:

    ```bash
    cd sample_multitool_agent
    ```

2.  **Install dependencies**:

    ```bash
    pip install -r requirements.txt
    ```

    _(Note: Ensure you have the ADK installed. If available on PyPI, use `pip install google-adk`. Otherwise, follow the specific ADK installation guide.)_

3.  **Configure Environment**:
    Create a `.env` file in the `multi_tool_agent` directory with your credentials:
    ```env
    GOOGLE_API_KEY=your_api_key_here
    # Or for OpenRouter/LiteLLM usage
    # OPENROUTER_API_KEY=your_openrouter_key
    ```

### 🏃‍♂️ Usage

**Command Line Interface:**

Run the agent using the ADK CLI:

```bash
adk run multi_tool_agent
```

**Web Interface:**

To run the agent with a web interface, use the following command:

```bash
adk web --port 8000
```

Once the agent is running, you can interact with it via the command line or the web UI:

```text
[user]: What's the weather in New York?
[agent]: The weather in New York is sunny with a temperature of 25 degrees Celsius.

[user]: What time is it there?
[agent]: The current time in New York is 2025-12-07 13:45:00 EST-0500.
```

## 🧠 Agent Architecture

The project is structured around the `Agent` class from Google ADK:

- **`agent.py`**: Defines the `weather_time_agent` and its tools.
- **Tools**:
  - `get_weather(city)`: Simulates weather data retrieval.
  - `get_current_time(city)`: Fetches current time using `zoneinfo`.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

---

_Built using Google ADK_
