
from src.cooking_agent.services.reminder_service import (
    get_tomorrow_reminder_plan
)


def main():
    print("Cooking Reminder Agent Started!")

    try:
        # Execute the complete reminder workflow
        reminder_plan = get_tomorrow_reminder_plan()

        print("\nReminder plan generated successfully!")

        print(f"Date: {reminder_plan['date']}")
        print(f"Day: {reminder_plan['day']}")

        print("\nMorning cooking:")
        for member in reminder_plan["morning"]:
            print(f"- {member}")

        print("\nEvening cooking:")
        for member in reminder_plan["evening"]:
            print(f"- {member}")

    except (FileNotFoundError, ValueError) as error:
        print(f"Unable to generate reminder plan: {error}")


if __name__ == "__main__":
    main()
