import sys
from datetime import datetime
from app.calendar_reader import load_calendar, filter_events_by_date, CalendarError
from app.weather import fetch_weather
from app.advisor import generate_advice

def format_event(event: dict) -> str:
    """
    Formats a single calendar event dictionary into a clean terminal string.
    """
    try:
        start_dt = datetime.fromisoformat(event["start"])
        end_dt = datetime.fromisoformat(event["end"])
        start_time = start_dt.strftime("%H:%M")
        end_time = end_dt.strftime("%H:%M")
    except Exception:
        # Fallback if isoformat parsing fails
        start_time = event["start"].split("T")[-1][:5]
        end_time = event["end"].split("T")[-1][:5]
        
    return f"  - [{start_time} - {end_time}] {event['title']} ({event['location']})"

def show_help():
    """
    Prints list of available commands and descriptions.
    """
    print("\nAvailable commands:")
    print("  help    - Show this help message")
    print("  events  - Show calendar events for today")
    print("  weather - Show current weather conditions")
    print("  advice  - Generate weather-aware schedule advice")
    print("  exit    - Exit the application")

def print_banner():
    """
    Prints a beautiful banner at CLI startup.
    """
    print("=========================================================")
    print("      CLI Weather-Schedule Personal Assistant REPL       ")
    print("      Type 'help' to see commands, or 'exit' to quit.    ")
    print("=========================================================")

def run_repl(calendar_path: str = "data/calendar.json"):
    """
    Starts the interactive CLI loop.
    """
    print_banner()
    
    while True:
        try:
            command = input("\nassistant> ").strip().lower()
        except (KeyboardInterrupt, EOFError):
            print("\nExiting. Goodbye!")
            break
            
        if not command:
            continue
            
        if command == "exit":
            print("Goodbye!")
            break
            
        elif command == "help":
            show_help()
            
        elif command == "events":
            today_str = datetime.now().strftime("%Y-%m-%d")
            print(f"\n--- Calendar Events for Today ({today_str}) ---")
            try:
                events = load_calendar(calendar_path)
                today_events = filter_events_by_date(events, today_str)
                if not today_events:
                    print("  No events scheduled for today.")
                else:
                    for event in today_events:
                        print(format_event(event))
            except CalendarError as e:
                print(f"Error loading calendar: {e}")
            except Exception as e:
                print(f"An unexpected error occurred while reading calendar: {e}")
                
        elif command == "weather":
            print("\n--- Current Weather (Houston, TX) ---")
            weather = fetch_weather()
            if weather["available"]:
                print(f"  Temperature: {weather['temperature']} C")
                print(f"  Conditions:  {weather['description']}")
            else:
                print(f"  Error: {weather['description']}")
                
        elif command == "advice":
            today_str = datetime.now().strftime("%Y-%m-%d")
            print(f"\n--- Schedule & Weather Advice ({today_str}) ---")
            
            # Load calendar events
            events = []
            calendar_ok = True
            try:
                events = load_calendar(calendar_path)
                today_events = filter_events_by_date(events, today_str)
            except CalendarError as e:
                print(f"  [Calendar Error] {e}")
                calendar_ok = False
                today_events = []
            except Exception as e:
                print(f"  [Calendar Error] Unexpected error: {e}")
                calendar_ok = False
                today_events = []
                
            # Fetch weather
            weather = fetch_weather()
            
            if not calendar_ok:
                print("  Cannot generate advice because calendar data is unavailable/corrupt.")
                continue
                
            # Display current state summary
            print("\n[Today's Schedule]")
            if not today_events:
                print("  No events scheduled for today.")
            else:
                for event in today_events:
                    print(format_event(event))
                    
            print("\n[Current Weather]")
            if weather["available"]:
                print(f"  Temperature: {weather['temperature']} C")
                print(f"  Conditions:  {weather['description']}")
            else:
                print(f"  Weather service is currently offline or unavailable.")
                
            # Generate and display advice
            advice = generate_advice(today_events, weather)
            print("\n[Advice]")
            for item in advice["advice_list"]:
                print(f"  - {item}")
                
        else:
            print(f"Unknown command: '{command}'. Type 'help' for a list of commands.")
