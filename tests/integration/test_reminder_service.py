
from datetime import date

import pytest

from src.cooking_agent.services.reminder_service import (
    get_tomorrow_reminder_plan
)


@pytest.fixture
def sample_schedule():
    return [
        {"day": "Sunday", "morning": ["Sakthi"], "evening": ["Sakthi"]},
        {"day": "Monday", "morning": ["Umar", "Shri Hari"], "evening": ["Nithesh"]},
        {"day": "Tuesday", "morning": ["Kamlesh", "Shri Hari"], "evening": ["Kamlesh", "Ashik"]},
        {"day": "Wednesday", "morning": ["Prithivi", "Kamlesh"], "evening": ["Yokesh", "Kamlesh"]},
        {"day": "Thursday", "morning": ["Prithivi", "Yokesh"], "evening": ["Yokesh", "Umar"]},
        {"day": "Friday", "morning": ["Prithivi", "Yokesh"], "evening": ["Shri Hari", "Sakthi"]},
        {"day": "Saturday", "morning": ["Prithivi", "Umar"], "evening": ["Umar", "Shri Hari"]}
    ]


def test_complete_reminder_workflow(sample_schedule):

    result = get_tomorrow_reminder_plan(
        reference_date=date(2026, 12, 8),
        schedule=sample_schedule
    )

    assert result["date"] == date(2026, 12, 9)
    assert result["day"] == "Wednesday"
    assert result["morning"] == ["Prithivi", "Kamlesh"]
    assert result["evening"] == ["Yokesh", "Kamlesh"]


def test_invalid_schedule_is_rejected(sample_schedule):

    sample_schedule[3]["morning"] = []

    with pytest.raises(ValueError):
        get_tomorrow_reminder_plan(
            reference_date=date(2026, 12, 8),
            schedule=sample_schedule
        )
