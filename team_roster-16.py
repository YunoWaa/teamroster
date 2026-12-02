# === Stage 16: Смена статуса ===
# Project: TeamRoster
from datetime import date

ALLOWED_TRANSITIONS = {
    "активный": {"подозрение", "запасной"},
    "запасной": {"подозрение", "восстановлен"},
    "подозрение": {"запасной", "исключен"},
    "исключен": set(),
    "восстановлен": {"активный", "запасной"},
}


class Player:
    def __init__(self, name, position, number, status="активный"):
        self.name = name
        self.position = position
        self.number = number
        self.status = status
        self.change_log = []

    def change_status(self, new_status, reason, changed=None):
        if changed is None:
            changed = date.today()
        if new_status not in ALLOWED_TRANSITIONS.get(self.status, set()):
            raise ValueError(
                f"Недопустимый переход статуса: {self.status} -> {new_status}"
            )
        if new_status == self.status:
            raise ValueError("Новый статус совпадает с текущим")
        self.status = new_status
        self.change_log.append(
            {
                "date": changed,
                "from": self.change_log[-1]["to"] if self.change_log else self.status,
                "to": new_status,
                "reason": reason,
            }
        )
        return self.status

    def get_history(self):
        return list(reversed(self.change_log))
