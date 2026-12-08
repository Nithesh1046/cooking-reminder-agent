
from datetime import date

from src.cooking_agent.schedule.date_utils import (
    get_tomorrow_date,
    get_tomorrow_day
)


def test_get_tomorrow_date():
    result = get_tomorrow_date(date(2026, 12, 8))

    assert result == date(2026, 12, 9)


def test_get_tomorrow_day():
    result = get_tomorrow_day(date(2026, 12, 8))

    assert result == "Wednesday"


def test_year_change():
    result = get_tomorrow_date(date(2026, 12, 31))

    assert result == date(2027, 1, 1)


def test_week_change():
    result = get_tomorrow_day(date(2026, 12, 12))

    assert result == "Sunday"
