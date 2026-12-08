
import pytest

from src.cooking_agent.schedule.schedule_validator import validate_schedule


def create_valid_schedule():
    """Create a sample valid weekly schedule."""

    return [
        {"day": "Monday", "morning": ["Umar"], "evening": ["Nithesh"]},
        {"day": "Tuesday", "morning": ["Kamlesh"], "evening": ["Ashik"]},
        {"day": "Wednesday", "morning": ["Prithivi"], "evening": ["Yokesh"]},
        {"day": "Thursday", "morning": ["Prithivi"], "evening": ["Umar"]},
        {"day": "Friday", "morning": ["Yokesh"], "evening": ["Sakthi"]},
        {"day": "Saturday", "morning": ["Umar"], "evening": ["Shri Hari"]},
        {"day": "Sunday", "morning": ["Sakthi"], "evening": ["Ashik"]}
    ]


def test_valid_schedule():
    schedule = create_valid_schedule()

    result = validate_schedule(schedule)

    assert result is None


def test_empty_morning_assignment():
    schedule = create_valid_schedule()
    schedule[0]["morning"] = []

    with pytest.raises(ValueError, match="No members assigned for morning"):
        validate_schedule(schedule)


def test_missing_weekday():
    schedule = create_valid_schedule()
    schedule.pop(0)

    with pytest.raises(ValueError, match="Missing weekdays"):
        validate_schedule(schedule)


def test_duplicate_weekday():
    schedule = create_valid_schedule()
    schedule.append(schedule[0].copy())

    with pytest.raises(ValueError, match="Duplicate weekday"):
        validate_schedule(schedule)


def test_duplicate_member():
    schedule = create_valid_schedule()
    schedule[0]["morning"] = ["Umar", "Umar"]

    with pytest.raises(ValueError, match="Duplicate member"):
        validate_schedule(schedule)
