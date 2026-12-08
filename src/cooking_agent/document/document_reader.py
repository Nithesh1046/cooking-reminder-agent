from pathlib import Path
from docx import Document
import re


PROJECT_ROOT = Path(__file__).resolve().parents[3]
SCHEDULE_FILE = PROJECT_ROOT / "data" / "cooking_schedule.docx"


def split_members(cell_text: str) -> list[str]:
    """Split member names and normalize spelling."""

    members = re.split(
        r"\s*(?:,|&|\band\b)\s*",
        cell_text.strip(),
        flags=re.IGNORECASE
    )

    result = []

    for name in members:
        name = name.strip()

        if not name:
            continue

        result.append(name)

    return result



def read_weekly_schedule(file_path: Path = SCHEDULE_FILE) -> list[dict]:
    """Read the weekly cooking schedule from a Word table."""

    if not file_path.exists():
        raise FileNotFoundError(
            f"Schedule document not found: {file_path}"
        )

    document = Document(file_path)

    if not document.tables:
        raise ValueError("No table found in the Word document.")

    schedule = []

    # This version expects the schedule in a table with:
    # Column 1 = Day, Column 2 = Morning, Column 3 = Evening
    table = document.tables[0]

    if len(table.columns) < 3:
        raise ValueError(
            "The schedule table must contain at least 3 columns."
        )

    for row in table.rows[1:]:
        day = row.cells[0].text.strip()
        morning_text = row.cells[1].text.strip()
        evening_text = row.cells[2].text.strip()

        if not day:
            continue

        schedule.append({
            "day": day,
            "morning": split_members(morning_text),
            "evening": split_members(evening_text)
        })

    if not schedule:
        raise ValueError("No schedule rows were found in the table.")

    print('Schedule loaded for validation sucessfully! (src: document_reader.py)')
    return schedule