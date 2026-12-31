# === Stage 26: Импорт из CSV ===
# Project: TeamRoster
import csv
import io
from typing import Dict, List, Optional


class Player:
    def __init__(self, name: str, position: str, number: int, status: str = "active"):
        self.name = name
        self.position = position
        self.number = number
        self.status = status

    def __repr__(self):
        return f"Player(name={self.name!r}, position={self.position!r}, number={self.number}, status={self.status!r})"


class Training:
    def __init__(self, title: str, date: str, players: List[Player] = None):
        self.title = title
        self.date = date
        self.players = players if players is not None else []

    def add_player(self, player: Player):
        self.players.append(player)

    def __repr__(self):
        return f"Training(title={self.title!r}, date={self.date!r}, players={len(self.players)})"


CSV_HEADER = ["name", "position", "number", "status"]


def _clean_row(row: List[str]) -> Optional[Dict[str, str]]:
    if row is None:
        return None
    cleaned = [str(value).strip() for value in row]
    if len(cleaned) < len(CSV_HEADER):
        return None
    if all(cell == "" for cell in cleaned):
        return None
    data = dict(zip(CSV_HEADER, cleaned))
    if not data["name"] and not data["position"] and not data["number"]:
        return None
    return data


def parse_player_row(row: List[str]) -> Optional[Player]:
    cleaned = _clean_row(row)
    if cleaned is None:
        return None
    try:
        number = int(cleaned["number"])
    except (ValueError, TypeError):
        number = 0
    return Player(
        name=cleaned["name"],
        position=cleaned["position"],
        number=number,
        status=cleaned["status"] if cleaned["status"] else "active",
    )


def parse_training_row(row: List[str]) -> Optional[Training]:
    cleaned = _clean_row(row)
    if cleaned is None:
        return None
    return Training(
        title=cleaned.get("title", "").strip(),
        date=cleaned.get("date", "").strip(),
    )


def parse_csv_string(csv_data: str, row_type: str) -> List:
    if csv_data is None or not csv_data.strip():
        return []
    reader = csv.reader(io.StringIO(csv_data))
    header = None
    objects = []
    for line in reader:
        if not line:
            continue
        if header is None:
            header = [field.strip() for field in line]
            continue
        if all(cell.strip() == "" for cell in line):
            continue
        values = [line[index].strip() for index in range(len(header))]
        if row_type == "player":
            objects.append(parse_player_row(values))
        elif row_type == "training":
            objects.append(parse_training_row(values))
    return objects


def parse_csv_file(file_path: str, row_type: str) -> List:
    with open(file_path, "r", encoding="utf-8", newline="") as file:
        return parse_csv_string(file.read(), row_type)


def main():
    sample = (
        "name,position,number,status\n"
        "Иванов,Вратарь,1,active\n"
        "Петров,Защитник,2,active\n"
        "Сидоров,Полузащитник,3,active\n\n"
        "Козлов,Нападающий,,active\n"
        "Смирнов,Нападающий,5,injured\n"
    )
    players = parse_csv_string(sample, "player")
    for player in players:
        print(player)


if __name__ == "__main__":
    main()
