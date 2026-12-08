
from datetime import date

from src.cooking_agent.schedule.date_utils import get_tomorrow_date


def get_tomorrow_assignments(
    schedule: list[dict],
    reference_date: date | None = None
) -> dict:
    """
    Find tomorrow's morning and evening cooking assignments.
    """

    # Step 1: Calculate tomorrow's date
    tomorrow = get_tomorrow_date(reference_date)

    # Step 2: Get tomorrow's weekday name
    tomorrow_day = tomorrow.strftime("%A")

    # Step 3: Find the matching weekday in the schedule
    for entry in schedule:

        if entry["day"].strip().lower() == tomorrow_day.lower():

            # Step 4: Return tomorrow's assignments
            return {
                "date": tomorrow,
                "day": tomorrow_day,
                "morning": entry["morning"],
                "evening": entry["evening"]
            }

    # Step 5: Handle missing weekday
    raise ValueError(
        f"No schedule found for {tomorrow_day}"
    )
print('Assigned members for tomarrow retrieved sucessfully! (src: assignment_selector.py)  ')
