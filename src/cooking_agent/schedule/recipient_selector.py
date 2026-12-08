
def get_reminder_recipients(
    assignments: dict,
    session: str
) -> list[str]:

    session = session.strip().lower()

    if session not in ["morning", "evening"]:
        raise ValueError(
            "Session must be either 'morning' or 'evening'"
        )

    recipients = assignments[session]
    print(f'Recipients for {session} session is {recipients}! (src: recipient_selector.py) ')
    return recipients
