import json
import os
from datetime import datetime

class CalendarError(Exception):
    """Base exception for calendar-related issues."""
    pass

class CalendarFileNotFoundError(CalendarError):
    """Raised when the calendar file is not found."""
    pass

class CalendarInvalidJsonError(CalendarError):
    """Raised when the calendar file has invalid JSON."""
    pass

class CalendarInvalidEventError(CalendarError):
    """Raised when a calendar event is invalid or incomplete."""
    pass

def load_calendar(file_path: str) -> list:
    """
    Loads and validates calendar events from a JSON file.
    
    Args:
        file_path (str): The path to the calendar JSON file.
        
    Returns:
        list: A list of validated event dictionaries.
        
    Raises:
        CalendarFileNotFoundError: If the file does not exist.
        CalendarInvalidJsonError: If the JSON cannot be parsed.
        CalendarInvalidEventError: If any event is missing required fields or has invalid dates.
    """
    if not os.path.exists(file_path):
        raise CalendarFileNotFoundError(f"Calendar file not found at: {file_path}")
        
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
    except json.JSONDecodeError as e:
        raise CalendarInvalidJsonError(f"Failed to parse calendar JSON: {e.msg}")
        
    if not isinstance(data, list):
        raise CalendarInvalidJsonError("Calendar data must be a JSON array (list of events)")
        
    validated_events = []
    required_fields = {"title", "start", "end", "location"}
    
    for index, event in enumerate(data):
        if not isinstance(event, dict):
            raise CalendarInvalidEventError(f"Event at index {index} is not a JSON object")
            
        missing_fields = required_fields - set(event.keys())
        if missing_fields:
            raise CalendarInvalidEventError(
                f"Event at index {index} ({event.get('title', 'Unknown')}) is missing required field(s): {', '.join(missing_fields)}"
            )
            
        # Validate that all required fields are strings
        for field in required_fields:
            if not isinstance(event[field], str):
                raise CalendarInvalidEventError(
                    f"Event field '{field}' at index {index} must be a string"
                )
        
        # Validate ISO 8601 format for start and end
        try:
            datetime.fromisoformat(event["start"])
        except ValueError:
            raise CalendarInvalidEventError(
                f"Event 'start' time '{event['start']}' at index {index} is not a valid ISO 8601 datetime format"
            )
            
        try:
            datetime.fromisoformat(event["end"])
        except ValueError:
            raise CalendarInvalidEventError(
                f"Event 'end' time '{event['end']}' at index {index} is not a valid ISO 8601 datetime format"
            )
            
        validated_events.append(event)
        
    return validated_events

def filter_events_by_date(events: list, target_date_str: str) -> list:
    """
    Filters events that occur on a target date (format: YYYY-MM-DD).
    
    Args:
        events (list): List of validated events.
        target_date_str (str): The date string to filter by (e.g. '2026-06-20').
        
    Returns:
        list: Filtered events.
    """
    filtered = []
    for event in events:
        try:
            event_date = event["start"][:10]
            if event_date == target_date_str:
                filtered.append(event)
        except Exception:
            continue
    return filtered
