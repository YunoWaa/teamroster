# === Stage 22: Календарная сетка ===
# Project: TeamRoster
from calendar import HTMLCalendar
from datetime import date, timedelta


class TrainingDay:
    def __init__(self, day, title=""):
        self.day = day
        self.title = title


class TeamRoster:
    def __init__(self):
        self.trainings = []

    def add_training(self, training):
        self.trainings.append(training)

    def get_trainings_for_month(self, year, month):
        return [
            t for t in self.trainings
            if t.day.year == year and t.day.month == month
        ]

    def render_month_grid(self, year, month):
        calendar = HTMLCalendar(year).formatmonth(year, month)
        lines = calendar.splitlines()
        first_line = lines[0].strip()
        separator = "=" * len(first_line)
        content = "\n".join(lines[1:])
        days_trainings = self.get_trainings_for_month(year, month)
        training_lines = []
        for training in days_trainings:
            line = f"{training.day.day} {training.title}"
            training_lines.append(line)
        training_content = "\n".join(training_lines)
        header = f"{first_line}\n{separator}"
        return f"{header}\n\n{content}\n\n{training_content}"


roster = TeamRoster()
roster.add_training(TrainingDay(date(2024, 7, 5), "Бег 10 км"))
roster.add_training(TrainingDay(date(2024, 7, 12), "Дриблинг"))
roster.add_training(TrainingDay(date(2024, 7, 19), "Тактика"))
print(roster.render_month_grid(2024, 7))
