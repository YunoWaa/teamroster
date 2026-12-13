# === Stage 20: Серии по дням ===
# Project: TeamRoster
from collections import defaultdict
from datetime import date


def _iter_player_actions(player_actions_by_player):
    for player, actions in player_actions_by_player.items():
        for action_date in actions:
            if isinstance(action_date, date):
                yield player, action_date


def _extend_series(player, current_date, player_actions_by_player):
    new_date = current_date + timedelta(days=1)
    while new_date in player_actions_by_player.get(player, set()):
        new_date = new_date + timedelta(days=1)
    return new_date


def calculate_streaks(player_actions_by_player):
    player_actions_by_player = defaultdict(set)
    for player, actions in _iter_player_actions(player_actions_by_player):
        player_actions_by_player[player].add(actions)

    streaks = {}
    for player, actions in player_actions_by_player.items():
        actions = sorted(actions)
        streaks[player] = []
        current_streak = []
        previous_date = None
        for action_date in actions:
            if previous_date is None:
                previous_date = action_date
                current_streak = [action_date]
            elif action_date == previous_date + timedelta(days=1):
                current_streak.append(action_date)
                previous_date = action_date
            else:
                streaks[player].append(current_streak)
                current_streak = [action_date]
                previous_date = action_date
        if current_streak:
            streaks[player].append(current_streak)
    return streaks
