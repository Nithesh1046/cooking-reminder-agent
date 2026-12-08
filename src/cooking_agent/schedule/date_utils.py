
from datetime import date, timedelta


def get_tomorrow_date(reference_date: date | None = None) -> date:
    """
    Return tomorrow's date.

    If reference_date is not provided,
    use today's date.
    """

    if reference_date is None:
        reference_date = date.today()

    tomorrow = reference_date + timedelta(days=1)

    return tomorrow
print('Date of tommarow fetched sucessfully! (src: date_utils.py)')


def get_tomorrow_day(reference_date: date | None = None) -> str:
    """Return tomorrow's weekday name."""

    tomorrow = get_tomorrow_date(reference_date)

    return tomorrow.strftime("%A")
print('Day of tomarrow fetched sucessfully! (src: date_utils.py)')

