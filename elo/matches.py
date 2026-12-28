import json
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path

@dataclass(frozen=True)
class Match:
    round: int
    date: str
    home_team: str
    away_team: str
    home_goals: int
    away_goals: int

def load_rounds(path: str | Path) -> dict[int, list[Match]]:
    with open(path, encoding="utf-8") as file:
        data = json.load(file)

    rounds = defaultdict(list)
    for entry in data["matches"]:
        round_number = int(entry["round"].split()[1])
        home_goals, away_goals = entry["score"]["ft"]

        match = Match(
            round=round_number,
            date=entry["date"],
            home_team=entry["team1"],
            away_team=entry["team2"],
            home_goals=home_goals,
            away_goals=away_goals,
        )
        rounds[round_number].append(match)

    return dict(sorted(rounds.items()))