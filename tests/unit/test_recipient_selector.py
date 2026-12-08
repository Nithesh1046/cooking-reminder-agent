
import pytest

from src.cooking_agent.schedule.recipient_selector import (
    get_reminder_recipients
)


def test_get_morning_recipients():

    assignments = {
        "morning": ["Prithivi", "Kamlesh"],
        "evening": ["Yokesh", "Kamlesh"]
    }

    result = get_reminder_recipients(assignments, "morning")

    assert result == ["Prithivi", "Kamlesh"]


def test_get_evening_recipients():

    assignments = {
        "morning": ["Prithivi", "Kamlesh"],
        "evening": ["Yokesh", "Kamlesh"]
    }

    result = get_reminder_recipients(assignments, "evening")

    assert result == ["Yokesh", "Kamlesh"]


def test_session_is_case_insensitive():

    assignments = {
        "morning": ["Prithivi", "Kamlesh"],
        "evening": ["Yokesh", "Kamlesh"]
    }

    result = get_reminder_recipients(assignments, "MORNING")

    assert result == ["Prithivi", "Kamlesh"]


def test_invalid_session():

    assignments = {
        "morning": ["Prithivi", "Kamlesh"],
        "evening": ["Yokesh", "Kamlesh"]
    }

    with pytest.raises(ValueError):
        get_reminder_recipients(assignments, "afternoon")
