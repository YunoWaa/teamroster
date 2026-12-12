# === Stage 19: Стартовый состав ===
# Project: TeamRoster
from collections import defaultdict


class Player:
    def __init__(self, name, position, number, status="active"):
        self.name = name
        self.position = position
        self.number = number
        self.status = status

    def __repr__(self):
        return f"Player({self.name}, {self.position}, #{self.number}, {self.status})"


class Training:
    def __init__(self, title, exercises):
        self.title = title
        self.exercises = exercises


def build_lineup(players, positions, required_per_position=3):
    roster_by_position = defaultdict(list)
    for player in players:
        if player.status == "active":
            roster_by_position[player.position].append(player)

    lineup = []
    for position in positions:
        candidates = roster_by_position.get(position, [])
        candidates.sort(key=lambda p: p.number)
        chosen = candidates[:required_per_position]
        lineup.extend(chosen)
    return lineup


def training_schedule(training):
    return [
        {"day": "Понедельник", "activity": f"{training.title} — разминка"},
        {"day": "Среда", "activity": f"{training.title} — тактика"},
        {"day": "Пятница", "activity": f"{training.title} — физподготовка"},
    ]


if __name__ == "__main__":
    players = [
        Player("Иванов", "Вратарь", 1, "active"),
        Player("Петров", "Вратарь", 2, "injured"),
        Player("Сидоров", "Защитник", 4, "active"),
        Player("Козлов", "Защитник", 5, "active"),
        Player("Морозов", "Защитник", 6, "active"),
        Player("Волков", "Защитник", 7, "active"),
        Player("Смирнов", "Полузащитник", 8, "active"),
        Player("Кузнецов", "Полузащитник", 10, "active"),
        Player("Орлов", "Полузащитник", 11, "active"),
        Player("Лебедев", "Нападающий", 9, "active"),
        Player("Попов", "Нападающий", 12, "active"),
        Player("Соколов", "Нападающий", 14, "active"),
    ]

    lineup = build_lineup(players, ["Вратарь", "Защитник", "Полузащитник", "Нападающий"])
    for p in lineup:
        print(p)

    training = Training("Еженедельная подготовка", ["Дриблинг", "Пас"])
    for session in training_schedule(training):
        print(session)
