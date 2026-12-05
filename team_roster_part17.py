# === Stage 17: Просмотр истории ===
# Project: TeamRoster
from datetime import datetime


def format_history_entry(entry):
    if not isinstance(entry, dict):
        return ""

    player_id = entry.get("id")
    name = entry.get("name", "Игрок")
    position = entry.get("position", "")
    number = entry.get("number", "")
    status = entry.get("status", "")
    created = entry.get("created", "")
    changed = entry.get("changed", "")

    title = f"{name} #{number}" if number else name
    subtitle = f"{position} · {status}" if status else position

    created_str = _format_date(created)
    changed_str = _format_date(changed)

    if created_str and changed_str:
        header = f"{title}\n{subtitle}\n{created_str} — {changed_str}"
    elif created_str:
        header = f"{title}\n{subtitle}\n{created_str}"
    else:
        header = f"{title}\n{subtitle}"

    return header


def _format_date(value):
    if isinstance(value, datetime):
        return value.strftime("%d.%m.%Y")
    if isinstance(value, str):
        try:
            return datetime.fromisoformat(value).strftime("%d.%m.%Y")
        except ValueError:
            return value
    return ""


if __name__ == "__main__":
    sample = {
        "id": "p123",
        "name": "Иванов Алексей",
        "position": "Нападающий",
        "number": "9",
        "status": "Активный",
        "created": "2024-03-15T10:30:00",
        "changed": "2024-03-20T14:45:00",
    }
    print(format_history_entry(sample))
