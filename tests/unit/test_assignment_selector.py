
from datetime import date

import pytest

from src.cooking_agent.schedule.assignment_selector import (
    get_tomorrow_assignments
)


def test_get_wednesday_assignments():

    schedule = [
        {
            "day": "Wednesday",
            "morning": ["Prithivi", "Kamlesh"],
            "evening": ["Yokesh", "Kamlesh"]
        }
    ]

    result = get_tomorrow_assignments(
        schedule,
        date(2026, 12, 8)
    )

    assert result["day"] == "Wednesday"
    assert result["morning"] == ["Prithivi", "Kamlesh"]
    assert result["evening"] == ["Yokesh", "Kamlesh"]


def test_get_sunday_assignments():

    schedule = [
        {
            "day": "Sunday",
            "morning": ["Sakthi", "Ashik", "Nithesh"],
            "evening": ["Sakthi", "Ashik", "Nithesh"]
        }
    ]

    result = get_tomorrow_assignments(
        schedule,
        date(2026, 12, 12)
    )

    assert result["day"] == "Sunday"
    assert result["morning"] == ["Sakthi", "Ashik", "Nithesh"]


def test_missing_tomorrow_schedule():

    schedule = [
        {
            "day": "Monday",
            "morning": ["Umar"],
            "evening": ["Nithesh"]
        }
    ]

    with pytest.raises(ValueError, match="No schedule found"):
        get_tomorrow_assignments(
            schedule,
            date(2026, 12, 8)
        )
def test_sunday_to_monday_transition():

    schedule = [
        {
            "day": "Monday",
            "morning": ["Umar", "Shri Hari"],
            "evening": ["Nithesh"]
        }
    ]

    result = get_tomorrow_assignments(
        schedule,
        date(2026, 12, 13)
    )

    assert result["day"] == "Monday"
    assert result["date"] == date(2026, 12, 14)


def test_year_end_transition():

    schedule = [
        {
            "day": "Friday",
            "morning": ["Prithivi", "Yokesh"],
            "evening": ["Shri Hari", "Sakthi"]
        }
    ]

    result = get_tomorrow_assignments(
        schedule,
        date(2026, 12, 31)
    )

    assert result["date"] == date(2027, 1, 1)
    assert result["day"] == "Friday"