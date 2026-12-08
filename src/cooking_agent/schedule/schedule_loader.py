
from pathlib import Path

from src.cooking_agent.document.document_reader import read_weekly_schedule
from src.cooking_agent.schedule.schedule_validator import validate_schedule


def load_validated_schedule(
    file_path: Path | None = None
) -> list[dict]:
    """
    Read the weekly schedule, validate it,
    and return the validated data.
    """

    if file_path is None:
        schedule = read_weekly_schedule()
    else:
        schedule = read_weekly_schedule(file_path)
    
    
    validate_schedule(schedule)

    return schedule
