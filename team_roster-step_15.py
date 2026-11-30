# === Stage 15: Статусы записей ===
# Project: TeamRoster
from enum import Enum


class PlayerStatus(Enum):
    SQUAD = "squad"
    TRAINING = "training"
    INJURED = "injured"
    SUSPENDED = "suspended"
    RESERVIST = "reservist"
    RETIRED = "retired"


class Player:
    def __init__(self, name, position, number, status=PlayerStatus.SQUAD):
        self.name = name
        self.position = position
        self.number = number
        self.status = status

    def transition(self, new_status):
        if new_status not in self._valid_transitions(self.status):
            raise ValueError(
                f"Недопустимый переход: {self.status.value} -> {new_status.value}"
            )
        self.status = new_status

    @staticmethod
    def _valid_transitions(current):
        transitions = {
            PlayerStatus.SQUAD: {
                PlayerStatus.TRAINING,
                PlayerStatus.INJURED,
                PlayerStatus.SUSPENDED,
                PlayerStatus.RESERVIST,
            },
            PlayerStatus.TRAINING: {
                PlayerStatus.SQUAD,
                PlayerStatus.INJURED,
                PlayerStatus.SUSPENDED,
                PlayerStatus.RESERVIST,
            },
            PlayerStatus.INJURED: {
                PlayerStatus.SQUAD,
                PlayerStatus.RESERVIST,
                PlayerStatus.RETIRED,
            },
            PlayerStatus.SUSPENDED: {
                PlayerStatus.SQUAD,
                PlayerStatus.RESERVIST,
            },
            PlayerStatus.RESERVIST: {
                PlayerStatus.SQUAD,
                PlayerStatus.RETIRED,
            },
            PlayerStatus.RETIRED: set(),
        }
        return transitions.get(current, set())


if __name__ == "__main__":
    player = Player("Иванов", "защитник", 3, PlayerStatus.SQUAD)
    print(player.status.value)
    player.transition(PlayerStatus.INJURED)
    print(player.status.value)
    player.transition(PlayerStatus.RETIRED)
    print(player.status.value)
    try:
        player.transition(PlayerStatus.SQUAD)
    except ValueError as exc:
        print(exc)
