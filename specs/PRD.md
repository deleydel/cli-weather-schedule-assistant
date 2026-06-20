# Product Requirements Document

## Project Title

CLI Weather-Schedule Personal Assistant

## Purpose

This project is a command-line personal assistant that helps a user plan their day by combining local schedule information with current weather data. The goal is to build a small but complete AI-assisted application while keeping the product intent, architecture, and testing strategy human-directed.

## Problem

Daily plans can be affected by weather conditions such as rain, cold temperature, or poor outdoor conditions. A user may have scheduled events but may not know how the weather should change their preparation. This app solves that problem by reading calendar events, fetching weather data from a public API, and generating short practical advice.

## Target User

The target user is a student or busy individual who wants quick weather-aware planning advice from the terminal.

## Core Features

The app must run as a CLI-based REPL with simple commands such as `help`, `events`, `weather`, `advice`, and `exit`. It must read a local `calendar.json` file containing events with `title`, `start`, `end`, and `location` fields. It must fetch weather data from a public API and combine the schedule and weather information to produce practical advice.

The advice generation will be rule-based. For example, if rain is expected, the assistant should recommend bringing an umbrella. If the temperature is cold, it should recommend warmer clothing. If an outdoor event is affected by poor weather, it should recommend preparing for weather disruption or reconsidering the activity.

## Inputs and Outputs

The app uses two inputs: a local `data/calendar.json` file and weather data from a public API. The output should be a clear terminal response showing relevant events, weather information, and concise advice. The user should not need to inspect raw JSON or API data.

## Scope and Constraints

This project should remain simple and focused. It does not need a web interface, database, login system, or advanced natural language understanding. The code should be modular, with separate files for CLI interaction, calendar reading, weather fetching, and advice generation.

## Success Criteria

The project is successful if the app runs from the command line, loads calendar events correctly, fetches weather data, generates weather-aware advice, and includes automated tests for the core logic. The implementation should stay aligned with this PRD, avoid unnecessary feature drift, and include tests that verify behavior rather than only checking whether the app starts.
