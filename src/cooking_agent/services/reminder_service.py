
from datetime import date

from src.cooking_agent.schedule.schedule_loader import (
    load_validated_schedule
)
from src.cooking_agent.schedule.schedule_validator import (
    validate_schedule
)
from src.cooking_agent.schedule.assignment_selector import (
    get_tomorrow_assignments
)
from src.cooking_agent.schedule.recipient_selector import (
    get_reminder_recipients
)


def get_tomorrow_reminder_plan(
    reference_date: date | None = None,
    schedule: list[dict] | None = None
) -> dict:

    # Step 1: Load the schedule if one was not provided
    if schedule is None:
        schedule = load_validated_schedule()
    else:
        validate_schedule(schedule)

    # Step 2: Get tomorrow's assignments
    assignments = get_tomorrow_assignments(
        schedule,
        reference_date
    )

    # Step 3: Select morning and evening recipients
    morning_recipients = get_reminder_recipients(
        assignments,
        "morning"
    )

    evening_recipients = get_reminder_recipients(
        assignments,
        "evening"
    )

    # Step 4: Return the complete reminder plan
    return {
        "date": assignments["date"],
        "day": assignments["day"],
        "morning": morning_recipients,
        "evening": evening_recipients
    }
