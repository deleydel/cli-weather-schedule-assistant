OUTDOOR_KEYWORDS = {"park", "walk", "outdoor", "run", "garden", "hike", "beach", "field", "pool", "yard", "patio", "stadium"}

def is_outdoor_event(event: dict) -> bool:
    """
    Determines if an event is outdoors based on title or location keywords.
    """
    location = event.get("location", "").lower()
    title = event.get("title", "").lower()
    return any(keyword in location or keyword in title for keyword in OUTDOOR_KEYWORDS)

def generate_advice(events: list, weather_data: dict) -> dict:
    """
    Generates generalized, schedule-aware advice by combining calendar events and weather data.
    
    Args:
        events (list): List of validated calendar event dictionaries.
        weather_data (dict): Dictionary containing:
            - 'temperature' (float or None)
            - 'rain_expected' (bool)
            - 'description' (str)
            - 'available' (bool)
            
    Returns:
        dict: A dictionary containing:
            - 'has_events' (bool): True if events list is not empty.
            - 'advice_list' (list of str): Conversational advice items.
            - 'summary' (str): Multi-line string of all advice combined.
    """
    result = {
        "has_events": len(events) > 0,
        "advice_list": [],
        "summary": ""
    }
    
    # 1. No scheduled events
    if not events:
        msg = "Your schedule is clear today."
        result["advice_list"].append(msg)
        result["summary"] = msg
        return result
        
    # 2. Weather unavailable
    if not weather_data or not weather_data.get("available", False):
        msg = "Weather-based advice is unavailable."
        result["advice_list"].append(msg)
        result["summary"] = msg
        return result
        
    temp = weather_data.get("temperature")
    rain_expected = weather_data.get("rain_expected", False)
    
    # Classify events generally
    travel_events = [e for e in events if e.get("location", "").lower() != "home"]
    outdoor_events = [e for e in events if is_outdoor_event(e)]
    outdoor_or_travel_events = [e for e in events if e.get("location", "").lower() != "home" or is_outdoor_event(e)]
    
    # 3. Rain expected: Recommend bringing an umbrella for travel between scheduled locations
    if rain_expected:
        if travel_events:
            result["advice_list"].append(
                "Since rain is expected, recommend bringing an umbrella for travel between scheduled locations."
            )
        else:
            result["advice_list"].append(
                "Rain is expected, but since all your events are at home, you won't need to travel in the wet weather."
            )
            
    # 4. Cold weather below 15°C: Recommend warmer clothing for the day’s scheduled activities
    if temp is not None and temp < 15.0:
        result["advice_list"].append(
            f"Cold weather expected today ({temp} C). Recommend warmer clothing for the day's scheduled activities."
        )
        
    # 5. Hot weather above 29°C: Recommend light clothing and hydration
    if temp is not None and temp > 29.0:
        if outdoor_or_travel_events:
            result["advice_list"].append(
                f"Hot weather expected today ({temp} C). Recommend light clothing and hydration, especially during outdoor or travel-related activities."
            )
        else:
            result["advice_list"].append(
                f"Hot weather expected today ({temp} C). Recommend light clothing and hydration."
            )
            
    # 6. Outdoor event and rain expected: Identify the relevant outdoor event by title and location
    if rain_expected and outdoor_events:
        for e in outdoor_events:
            result["advice_list"].append(
                f"Outdoor event and rain expected: For '{e['title']}' at {e['location']}, recommend preparing for weather disruption or considering rescheduling."
            )
            
    # 7. No weather advice generated
    if not result["advice_list"]:
        result["advice_list"].append("No weather-based adjustments are needed for your schedule today.")
        
    result["summary"] = "\n".join(result["advice_list"])
    return result
