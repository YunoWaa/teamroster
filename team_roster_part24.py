# === Stage 24: Что требует внимания ===
# Project: TeamRoster
from datetime import datetime


class AttentionReport:
    def __init__(self):
        self.overdue = []
        self.stuck = []
        self.incomplete = []

    def add_overdue(self, record, days_late):
        self.overdue.append({"record": record, "days_late": days_late})

    def add_stuck(self, record, time_stuck):
        self.stuck.append({"record": record, "time_stuck": time_stuck})

    def add_incomplete(self, record, missing_fields):
        self.incomplete.append({"record": record, "missing_fields": missing_fields})


def build_attention_report(records, now=None):
    if now is None:
        now = datetime.now()

    report = AttentionReport()

    for record in records:
        if not isinstance(record, dict):
            report.add_incomplete(record, list(record.keys()))
            continue

        missing = [key for key in record.keys() if not record.get(key)]
        if missing:
            report.add_incomplete(record, missing)
            continue

        status = record.get("status")
        scheduled = record.get("scheduled_at")
        start = record.get("start_at")

        if scheduled is not None:
            scheduled_dt = datetime.fromisoformat(scheduled)
            if scheduled_dt < now:
                report.add_overdue(record, (now - scheduled_dt).days)

        if start is not None:
            start_dt = datetime.fromisoformat(start)
            if start_dt < now:
                end = record.get("end_at")
                if end is None:
                    report.add_stuck(record, (now - start_dt).total_seconds())
                else:
                    end_dt = datetime.fromisoformat(end)
                    if end_dt < start_dt:
                        report.add_stuck(
                            record,
                            (start_dt - end_dt).total_seconds(),
                        )

    return report


def summarize_attention(report):
    lines = ["Сводка: что требует внимания"]
    lines.append(f"  Просрочено: {len(report.overdue)}")
    lines.append(f"  Застряло: {len(report.stuck)}")
    lines.append(f"  Неполно: {len(report.incomplete)}")
    return "\n".join(lines)
