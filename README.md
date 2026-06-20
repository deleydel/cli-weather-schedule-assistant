# CLI Weather-Schedule Personal Assistant

A terminal-based personal assistant that helps users plan their day by combining local schedule information (from a `calendar.json` file) with real-time weather data fetched from the public Open-Meteo API. It utilizes rule-based advice generation to provide recommendations (e.g., bringing an umbrella, wearing warmer clothing, rescheduling outdoor activities under rain).

## Prerequisites

- Python 3.8 or higher.
- Internet connection (to query the public weather API).

## Installation

1. Navigate to the repository directory.
2. Install the required test dependencies (e.g., `pytest`):
   ```powershell
   python -m pip install -r requirements.txt
   ```
   *(Note: No third-party API client or request libraries are required. Weather fetching uses standard library `urllib`.)*

## Running the Application

To start the interactive command-line REPL:
```powershell
python app/main.py
```

By default, the assistant reads from `data/calendar.json`. If you want to specify a custom calendar file path, pass it as a command line argument:
```powershell
python app/main.py path/to/your/calendar.json
```

### REPL Commands

Once the assistant prompt `assistant>` is active, you can enter the following commands:
- `help`    : Show available commands.
- `events`  : Load and show calendar events scheduled for today (matching the current system local date).
- `weather` : Fetch and display the current weather for the configured demo location (defaults to Houston, TX).
- `advice`  : Load today's schedule, fetch current weather, and print combined planning advice.
- `exit`    : Close the personal assistant.

---

## Running Tests

Automated tests are written using `pytest`. They verify calendar loader validations, error cases, and rule-based advice decisions.

To execute the test suite:
```powershell
python -m pytest
```
