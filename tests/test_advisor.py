from app.advisor import generate_advice, is_outdoor_event

def test_no_events():
    events = []
    weather = {
        "temperature": 22.0,
        "rain_expected": False,
        "description": "Clear sky",
        "available": True
    }
    advice = generate_advice(events, weather)
    assert not advice["has_events"]
    # Verify meaning: clear schedule
    assert any("clear" in msg.lower() for msg in advice["advice_list"])

def test_weather_unavailable():
    events = [
        {
            "title": "Mock Meeting",
            "start": "2026-06-20T09:00:00",
            "end": "2026-06-20T10:00:00",
            "location": "Office"
        }
    ]
    weather = {
        "temperature": None,
        "rain_expected": False,
        "description": "Weather API unavailable",
        "available": False
    }
    advice = generate_advice(events, weather)
    assert advice["has_events"]
    # Verify meaning: weather unavailable
    assert any("weather-based advice" in msg.lower() and "unavailable" in msg.lower() for msg in advice["advice_list"])

def test_rain_expected_indoor_travel():
    events = [
        {
            "title": "Mock Exam",
            "start": "2026-06-20T09:00:00",
            "end": "2026-06-20T10:00:00",
            "location": "Classroom Building A"
        }
    ]
    weather = {
        "temperature": 20.0,
        "rain_expected": True,
        "description": "Showers",
        "available": True
    }
    advice = generate_advice(events, weather)
    
    # Verify meaning: umbrella advice for travel between scheduled locations
    umbrella_msgs = [msg.lower() for msg in advice["advice_list"] if "umbrella" in msg.lower()]
    assert len(umbrella_msgs) == 1
    assert "travel" in umbrella_msgs[0]
    assert "scheduled locations" in umbrella_msgs[0]
    
    # Verify meaning: should NOT suggest rescheduling or disruption for indoor travel
    assert not any("rescheduling" in msg.lower() or "disruption" in msg.lower() for msg in advice["advice_list"])

def test_rain_expected_all_home():
    events = [
        {
            "title": "Mock Studying",
            "start": "2026-06-20T09:00:00",
            "end": "2026-06-20T10:00:00",
            "location": "Home"
        }
    ]
    weather = {
        "temperature": 20.0,
        "rain_expected": True,
        "description": "Rainy",
        "available": True
    }
    advice = generate_advice(events, weather)
    
    # Verify meaning: all events are at home and travel in rain is not needed
    home_msgs = [msg.lower() for msg in advice["advice_list"] if "home" in msg.lower() and "travel" in msg.lower()]
    assert len(home_msgs) == 1
    # Verify meaning: should NOT recommend bringing an umbrella for travel
    assert not any("umbrella" in msg.lower() and "scheduled locations" in msg.lower() for msg in advice["advice_list"])

def test_rain_expected_outdoor():
    events = [
        {
            "title": "Mock Soccer Practice",
            "start": "2026-06-20T18:00:00",
            "end": "2026-06-20T19:00:00",
            "location": "Outdoor Turf Field C"
        }
    ]
    weather = {
        "temperature": 22.0,
        "rain_expected": True,
        "description": "Rainy",
        "available": True
    }
    advice = generate_advice(events, weather)
    
    # Verify meaning: umbrella advice for travel between scheduled locations
    assert any("umbrella" in msg.lower() and "travel" in msg.lower() and "scheduled locations" in msg.lower() for msg in advice["advice_list"])
    
    # Verify meaning: specifically identify and suggest reschedule/disruption for the outdoor activity
    disruption_msgs = [msg.lower() for msg in advice["advice_list"] if "rescheduling" in msg.lower() or "disruption" in msg.lower()]
    assert len(disruption_msgs) == 1
    assert "mock soccer practice" in disruption_msgs[0]
    assert "outdoor turf field c" in disruption_msgs[0]
    assert "outdoor" in disruption_msgs[0]

def test_cold_weather():
    events = [
        {
            "title": "Mock Work",
            "start": "2026-06-20T09:00:00",
            "end": "2026-06-20T10:00:00",
            "location": "Office"
        }
    ]
    weather = {
        "temperature": 11.5,
        "rain_expected": False,
        "description": "Cold",
        "available": True
    }
    advice = generate_advice(events, weather)
    
    # Verify meaning: cold temperature, warmer clothing, activities
    cold_msgs = [msg.lower() for msg in advice["advice_list"] if "cold" in msg.lower()]
    assert len(cold_msgs) == 1
    assert "warm clothing" in cold_msgs[0] or "warmer clothing" in cold_msgs[0]
    assert "activities" in cold_msgs[0]

def test_hot_weather_outdoor_travel():
    events = [
        {
            "title": "Mock Walk",
            "start": "2026-06-20T09:00:00",
            "end": "2026-06-20T10:00:00",
            "location": "Park Trail"
        }
    ]
    weather = {
        "temperature": 33.0,
        "rain_expected": False,
        "description": "Hot",
        "available": True
    }
    advice = generate_advice(events, weather)
    
    # Verify meaning: hot weather, light clothing, hydration, outdoor/travel
    hot_msgs = [msg.lower() for msg in advice["advice_list"] if "hot" in msg.lower()]
    assert len(hot_msgs) == 1
    assert "light clothing" in hot_msgs[0]
    assert "hydration" in hot_msgs[0] or "hydrated" in hot_msgs[0]
    assert "outdoor" in hot_msgs[0] or "travel" in hot_msgs[0]

def test_hot_weather_all_home():
    events = [
        {
            "title": "Mock Coding",
            "start": "2026-06-20T09:00:00",
            "end": "2026-06-20T10:00:00",
            "location": "Home"
        }
    ]
    weather = {
        "temperature": 33.0,
        "rain_expected": False,
        "description": "Hot",
        "available": True
    }
    advice = generate_advice(events, weather)
    
    # Verify meaning: hot weather, light clothing, hydration (without outdoor/travel specificity)
    hot_msgs = [msg.lower() for msg in advice["advice_list"] if "hot" in msg.lower()]
    assert len(hot_msgs) == 1
    assert "light clothing" in hot_msgs[0]
    assert "hydration" in hot_msgs[0] or "hydrated" in hot_msgs[0]
    assert "outdoor" not in hot_msgs[0] and "travel" not in hot_msgs[0]

def test_is_outdoor_event():
    # Verify outdoor locations/titles
    assert is_outdoor_event({"title": "Mock Meeting", "location": "Park Trail"})
    assert is_outdoor_event({"title": "Soccer Game", "location": "Outdoor Field"})
    
    # Verify indoor locations/titles
    assert not is_outdoor_event({"title": "Coding Session", "location": "Library"})
    assert not is_outdoor_event({"title": "Sleeping", "location": "Home"})
