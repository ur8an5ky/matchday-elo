from pathlib import Path
import pytest
from elo.matches import load_rounds

DATA_PATH = Path(__file__).parent.parent / "data" / "premier-league-2024-25.json"

@pytest.fixture
def rounds():
    return load_rounds(DATA_PATH)

def test_has_38_rounds_in_order(rounds):
    assert list(rounds) == list(range(1, 39))

def test_each_round_has_10_matches(rounds):
    for matches in rounds.values():
        assert len(matches) == 10

def test_each_team_plays_once_per_round(rounds):
    test_set = set()
    for matches in rounds.values():
        for match in matches:
            test_set.add(match.home_team)
            test_set.add(match.away_team)
    assert len(test_set) == 20

def test_first_match(rounds):
    match = rounds[1][0]
    assert match.home_team == "Manchester United FC"
    assert match.away_team == "Fulham FC"
    assert match.home_goals == 1
    assert match.away_goals == 0


def test_total_goals(rounds):
    total = 0
    for matches in rounds.values():
        for match in matches:
            total += match.home_goals + match.away_goals
    assert total == 1115