# === Stage 21: Топ записей ===
# Project: TeamRoster
from collections import Counter


def top_players(players, field, limit):
    """Возвращает top-N игроков по указанному показателю.

    players - список объектов с атрибутом field (или словарь).
    field - имя атрибута/ключа, по которому ранжируем.
    limit - сколько записей вернуть (по возрастанию).
    """
    if not isinstance(players, list):
        raise TypeError("players должен быть списком")
    if limit is None or limit <= 0:
        raise ValueError("limit должен быть положительным целым")

    def _key(record):
        if isinstance(record, dict):
            return record.get(field, float("-inf"))
        return getattr(record, field, float("-inf"))

    return sorted(players, key=_key, reverse=True)[:limit]


def top_players_by_status(players, status, limit):
    """Возвращает top-N игроков с указанным статусом по номеру.

    Используется как вспомогательный интерфейс: сначала фильтруем
    по статусу, затем применяем топ-N по номеру среди оставшихся.
    """
    active = [p for p in players if getattr(p, "status", None) == status]
    return top_players(active, "number", limit)


def most_common_positions(players, limit):
    """Возвращает топ-N самых частых позиций в команде.

    Полезно при формировании стартового состава: показывает,
    какие позиции представлены чаще всего.
    """
    counter = Counter(getattr(p, "position", None) for p in players)
    return counter.most_common(limit)


if __name__ == "__main__":
    class Player:
        def __init__(self, name, position, number, status):
            self.name = name
            self.position = position
            self.number = number
            self.status = status

    squad = [
        Player("Иванов", "Защита", 3, "активен"),
        Player("Смирнов", "Атака", 9, "активен"),
        Player("Кузнецов", "Защита", 4, "активен"),
        Player("Попов", "Голкипер", 1, "активен"),
        Player("Волков", "Атака", 10, "активен"),
        Player("Орлов", "Защита", 2, "активен"),
    ]

    print("Топ-3 по номеру:", [p.name for p in top_players(squad, "number", 3)])
    print("Топ-2 по статусу:", [p.name for p in top_players_by_status(squad, "активен", 2)])
    print("Самые частые позиции:", most_common_positions(squad, 2))
