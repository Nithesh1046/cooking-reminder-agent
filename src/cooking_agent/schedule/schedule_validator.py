
WEEKDAYS = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
]

REQUIRED_SESSIONS = ["morning", "evening"]


def validate_schedule(schedule: list[dict]) -> None:
    """Validate the structure and contents of a weekly schedule."""

    if not isinstance(schedule, list):
        raise TypeError("Schedule must be a list.")

    errors = []
    seen_days = set()

    for index, entry in enumerate(schedule):

        if not isinstance(entry, dict):
            errors.append(f"Row {index + 1}: Invalid schedule entry.")
            continue

        day = entry.get("day")

        if not isinstance(day, str) or not day.strip():
            errors.append(f"Row {index + 1}: Missing or invalid day.")
            continue

        day = day.strip().capitalize()

        if day not in WEEKDAYS:
            errors.append(f"Invalid weekday: {day}")
            continue

        if day in seen_days:
            errors.append(f"Duplicate weekday: {day}")
        else:
            seen_days.add(day)
            # print(f'Seen days: {seen_days}')

        for session in REQUIRED_SESSIONS:

            members = entry.get(session)
            # print(f'Members for {day} s {session} session: {members}')

            if not isinstance(members, list):
                errors.append(
                    f"{day}: {session} must be a list."
                )
                continue

            if not members:
                errors.append(
                    f"{day}: No members assigned for {session}."
                )
                continue

            cleaned_members = []

            for member in members:
                if not isinstance(member, str) or not member.strip():
                    errors.append(
                        f"{day}: Invalid member in {session}."
                    )
                else:
                    cleaned_members.append(member.strip().lower())

            if len(cleaned_members) != len(set(cleaned_members)):
                errors.append(
                    f"{day}: Duplicate member in {session}."
                )

    missing_days = set(WEEKDAYS) - seen_days

    if missing_days:
        errors.append(
            f"Missing weekdays: {', '.join(sorted(missing_days))}"
        )

    if errors:
        raise ValueError(
            "Schedule validation failed:\n- "
            + "\n- ".join(errors)
        )
    print('Schedule validated sucessfully (src: schedule_validator.py)')
