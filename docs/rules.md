# AI Agent Rules and Development Constraints

## Purpose of This File

This file defines the constraints the AI coding agent must follow while building the project. The product requirements are defined in `specs/PRD.md`. The AI agent must use the PRD as the source of truth and implement the app within the boundaries defined here.

## Agent Role

The AI agent is an implementation assistant, not the product owner. The human developer owns the intent, structure, review, and final submission. The agent should write code that follows the PRD, but it should not invent extra features, change the app purpose, or expand the scope without explicit instruction.

## Required App Scope

Build a small CLI-based REPL personal assistant. The app must run in the terminal and allow the user to enter simple commands. It must read a local schedule from `data/calendar.json`, fetch weather data from a public weather API, and generate practical advice by combining the schedule and weather information.

This project should remain focused on the assignment requirements. Do not add a web interface, database, login system, account management, dashboard, mobile app, or unrelated features.

## Required Project Structure

Keep the codebase modular and keep files small. Separate user interaction from application logic.

Expected structure:


app/
  main.py
  cli.py
  calendar_reader.py
  weather.py
  advisor.py

data/
  calendar.json

specs/
  PRD.md

docs/
  rules.md

tests/
  test_calendar_reader.py
  test_advisor.py

README.md
requirements.txt


Module responsibilities:


main.py              starts the application
cli.py               handles REPL commands and terminal interaction
calendar_reader.py   loads and validates calendar events
weather.py           fetches and formats weather data
advisor.py           generates advice from schedule and weather data


Business logic must not be hidden inside print statements. The CLI should call functions from the other modules and display their results.

## Calendar Requirements

The app must read schedule data from `data/calendar.json`.

Each event must include:


title
start
end
location


The calendar reader should handle missing files, invalid JSON, and incomplete event records gracefully. The app should show a clear message instead of crashing.

## Weather Requirements

Weather data must come from a public weather API such as Open-Meteo. The weather module should handle the API request and return clean weather information for the rest of the app to use.

Weather results should not be hardcoded in the CLI. If the API fails or weather data is unavailable, the app should continue running and explain that weather-based advice cannot be generated.

## Advice Requirements

Advice generation should be based on logical rules and AI agent interpretations of weather and calendar events. The advice logic should be predictable, testable, and generalizable to any valid `calendar.json`.

The advice module must combine calendar and weather information in a meaningful way. Advice should distinguish between general daily weather preparation, travel between scheduled locations, and outdoor activities.

At minimum, it should handle these cases:

- Rain expected: Recommend bringing an umbrella for travel between scheduled locations when the user has events away from home.
- Outdoor event and rain expected: Identify the relevant outdoor event by title and location and recommend preparing for weather disruption or considering rescheduling.
- Indoor events: Do not describe indoor events such as classes, meetings, or study sessions as directly weather-sensitive. They may only be included indirectly as part of travel between locations.
- Cold weather below 15°C: Recommend warmer clothing for the day’s scheduled activities.
- Hot weather above 29°C: Recommend light clothing and hydration, especially when outdoor or travel-related activities exist.
- No scheduled events: Inform the user that the schedule is clear.
- Weather unavailable: Show the schedule and explain that weather-based advice is unavailable.

The advice logic must be implemented in `advisor.py` and must be testable without running the full CLI.

## REPL Command Requirements

The CLI should support simple commands such as:


help
events
weather
advice
exit


The app should respond clearly to unknown commands and should not crash because of invalid user input.

## Testing Requirements

Add automated tests in the `tests/` folder. Tests should prove that the core logic works, not only that the app starts.

At minimum, tests must cover:


loading valid calendar events
handling invalid or incomplete calendar data
generating umbrella advice when rain is expected
generating warm clothing advice when temperature is cold
returning a clear schedule message when there are no events
handling unavailable weather data


Tests should be written so they can run with `pytest`.


## README Requirements

In README briefly explain what the app does, how to install dependencies, how to run the app, and how to run the tests.


## Change Control

Do not modify unrelated files when implementing a feature. Keep changes small, reviewable, and aligned with `specs/PRD.md`.

If a requirement is unclear, choose the simplest interpretation that satisfies the assignment. The final project should show that the human developer provided the strategy, structure, and constraints while the AI agent assisted with implementation.
