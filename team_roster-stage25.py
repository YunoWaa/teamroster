# === Stage 25: Рекомендации ===
# Project: TeamRoster
def recommend_next_action(players, trainings, matches):
    """Рекомендует следующее действие на основе текущего состояния данных.

    Args:
        players: список объектов с полями name, position, number, status.
        trainings: список выполненных тренировок (для подсчёта частоты).
        matches: список матчей (для подсчёта игровой нагрузки).

    Returns:
        строка с рекомендацией действия.
    """
    if not players:
        return "Состав пуст: запланируйте набор новых игроков."

    active_players = [p for p in players if p.get("status") == "active"]
    if not active_players:
        return "Нет активных игроков: проверьте статусы в системе."

    position_counts = {}
    for player in active_players:
        pos = player.get("position", "unknown")
        position_counts[pos] = position_counts.get(pos, 0) + 1

    most_needed = _find_understaffed_position(position_counts, active_players)
    if most_needed:
        return "Укрепить позицию '%s' — недостаточно игроков, запланируйте тренировку по ней." % most_needed

    recent_trainings = trainings[-3:] if trainings else []
    if recent_trainings:
        return "Отдых: последняя тренировка проведена недавно, запланируйте восстановление."

    upcoming = matches and matches[0]
    if upcoming:
        return "Подготовиться к матчу: организовывать сбор и разминку."

    return "Продолжать плановые тренировки для поддержания формы состава."


def _find_understaffed_position(position_counts, active_players):
    """Находит позицию с минимальным числом игроков среди основных."""
    main_positions = {"attack", "midfield", "defense", "goalkeeper"}
    candidates = {
        pos: count
        for pos, count in position_counts.items()
        if pos in main_positions
    }
    if not candidates:
        return None
    return min(candidates, key=candidates.get)
