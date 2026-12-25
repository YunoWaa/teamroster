# === Stage 23: Ключевые метрики ===
# Project: TeamRoster
import statistics
import datetime


class PlayerStats:
    def __init__(self, player):
        self.player = player
        self.games_played = 0
        self_goals = 0
        self_assists = 0
        self_minutes = 0
        self_yellow_cards = 0
        self_red_cards = 0

    def record_goal(self, minutes=0):
        self_goals += 1
        self_minutes += minutes

    def record_assist(self, minutes=0):
        self_assists += 1
        self_minutes += minutes

    def record_minutes(self, minutes):
        self_minutes += minutes

    def record_yellow(self):
        self_yellow_cards += 1

    def record_red(self):
        self_red_cards += 1

    def update_game_record(self):
        self_games_played += 1

    def average_rating(self):
        if self_games_played == 0:
            return 0.0
        return round((self_goals * 2 + self_assists + 0.2 * self_minutes) / self_games_played, 2)


class TrainingSession:
    def __init__(self, name, date, players):
        self.name = name
        self.date = date
        self.players = players
        self.duration = 0
        self.notes = ""

    def add_minutes(self, minutes):
        self.duration += minutes


class Match:
    def __init__(self, opponent, date, result):
        self.opponent = opponent
        self.date = date
        self.result = result
        self.players = []


def calculate_team_metrics(roster, matches, trainings):
    metrics = {}
    players = roster.players if hasattr(roster, 'players') else roster
    match_list = matches if isinstance(matches, list) else [matches]
    training_list = trainings if isinstance(trainings, list) else [trainings]

    for player in players:
        stats = PlayerStats(player)
        if hasattr(player, 'stats'):
            stats.games_played = player.stats.games_played
            stats_goals = getattr(player.stats, 'goals', 0)
            stats_assists = getattr(player.stats, 'assists', 0)
            stats_minutes = getattr(player.stats, 'minutes', 0)
            stats_yellow = getattr(player.stats, 'yellow_cards', 0)
            stats_red = getattr(player.stats, 'red_cards', 0)
            stats.record_goal(stats_goals)
            stats.record_assist(stats_assists)
            stats.record_minutes(stats_minutes)
            stats.record_yellow(stats_yellow)
            stats.record_red(stats_red)
            stats.update_game_record()
        metrics[player.name] = stats

    total_goals = sum(s_goals for _, s in metrics.items())
    total_assists = sum(s_assists for _, s in metrics.items())
    total_minutes = sum(s_minutes for _, s in metrics.items())
    total_cards = sum(s_yellow + s_red for _, s in metrics.items())

    if match_list:
        total_goals_conceded = sum(getattr(m, 'goals_conceded', 0) for m in match_list)
        total_goals_scored = sum(getattr(m, 'goals_scored', 0) for m in match_list)
        win_count = sum(1 for m in match_list if getattr(m, 'result', '') == 'win')
        avg_rating = statistics.mean([s.average_rating() for s in metrics.values()])
    else:
        total_goals_conceded = 0
        total_goals_scored = 0
        win_count = 0
        avg_rating = 0.0

    metrics.update({
        'total_players': len(players),
        'total_goals': total_goals,
        'total_assists': total_assists,
        'total_minutes': total_minutes,
        'total_cards': total_cards,
        'goals_scored': total_goals_scored,
        'goals_conceded': total_goals_conceded,
        'wins': win_count,
        'average_rating': avg_rating,
    })
    return metrics


def print_metrics(metrics):
    print("=" * 40)
    print("КЛЮЧЕВЫЕ МЕТРИКИ КОМАНДЫ")
    print("=" * 40)
    print(f"Всего игроков: {metrics.get('total_players', 0)}")
    print(f"Всего голов: {metrics.get('total_goals', 0)}")
    print(f"Всего ассистов: {metrics.get('total_assists', 0)}")
    print(f"Всего минут на поле: {metrics.get('total_minutes', 0)}")
    print(f"Всего карточек: {metrics.get('total_cards', 0)}")
    print("-" * 40)
    print("Топ игроков по рейтингу:")
    top_players = sorted(metrics.items(), key=lambda x: x[1].average_rating(), reverse=True)
    for name, stats in top_players[:5]:
        print(f"{name}: рейтинг {stats.average_rating()}")
    print("-" * 40)
    if 'goals_scored' in metrics:
        print(f"Голы забитые: {metrics.get('goals_scored', 0)}")
        print(f"Голы пропущенные: {metrics.get('goals_conceded', 0)}")
        print(f"Побед: {metrics.get('wins', 0)}")
        print(f"Средний рейтинг: {metrics.get('average_rating', 0.0)}")
    print("=" * 40)
