import pytest
import json
from app.calendar_reader import (
    load_calendar,
    filter_events_by_date,
    CalendarFileNotFoundError,
    CalendarInvalidJsonError,
    CalendarInvalidEventError
)

def test_load_valid_calendar(tmp_path):
    events = [
        {
            "title": "Morning Class",
            "start": "2026-06-20T09:00:00",
            "end": "2026-06-20T10:15:00",
            "location": "University Campus"
        },
        {
            "title": "Research Meeting",
            "start": "2026-06-20T10:45:00",
            "end": "2026-06-20T11:30:00",
            "location": "Engineering Building"
        }
    ]
    file = tmp_path / "valid_calendar.json"
    file.write_text(json.dumps(events), encoding='utf-8')
    
    loaded = load_calendar(str(file))
    assert len(loaded) == 2
    assert loaded[0]["title"] == "Morning Class"
    assert loaded[1]["location"] == "Engineering Building"

def test_missing_file():
    with pytest.raises(CalendarFileNotFoundError):
        load_calendar("non_existent_file.json")

def test_invalid_json(tmp_path):
    file = tmp_path / "malformed.json"
    file.write_text("{invalid json}", encoding='utf-8')
    
    with pytest.raises(CalendarInvalidJsonError):
        load_calendar(str(file))

def test_invalid_json_not_list(tmp_path):
    file = tmp_path / "not_a_list.json"
    file.write_text(json.dumps({"title": "Not in a list"}), encoding='utf-8')
    
    with pytest.raises(CalendarInvalidJsonError):
        load_calendar(str(file))

def test_missing_required_fields(tmp_path):
    incomplete_events = [
        {
            "title": "Morning Class",
            "start": "2026-06-20T09:00:00",
            # missing end and location
        }
    ]
    file = tmp_path / "incomplete.json"
    file.write_text(json.dumps(incomplete_events), encoding='utf-8')
    
    with pytest.raises(CalendarInvalidEventError):
        load_calendar(str(file))

def test_invalid_datetime_format(tmp_path):
    invalid_date_events = [
        {
            "title": "Morning Class",
            "start": "invalid-datetime-string",
            "end": "2026-06-20T10:15:00",
            "location": "University Campus"
        }
    ]
    file = tmp_path / "invalid_date.json"
    file.write_text(json.dumps(invalid_date_events), encoding='utf-8')
    
    with pytest.raises(CalendarInvalidEventError):
        load_calendar(str(file))

def test_filter_events_by_date():
    events = [
        {
            "title": "Morning Class",
            "start": "2026-06-20T09:00:00",
            "end": "2026-06-20T10:15:00",
            "location": "University Campus"
        },
        {
            "title": "Tomorrow Event",
            "start": "2026-06-21T10:00:00",
            "end": "2026-06-21T11:00:00",
            "location": "Home"
        }
    ]
    filtered_today = filter_events_by_date(events, "2026-06-20")
    assert len(filtered_today) == 1
    assert filtered_today[0]["title"] == "Morning Class"
    
    filtered_tomorrow = filter_events_by_date(events, "2026-06-21")
    assert len(filtered_tomorrow) == 1
    assert filtered_tomorrow[0]["title"] == "Tomorrow Event"
    
    filtered_empty = filter_events_by_date(events, "2026-06-22")
    assert len(filtered_empty) == 0
