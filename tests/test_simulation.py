import pytest
from elo.matches import Match
from elo.simulation import match_score, predict_round, play_round

@pytest.fixture
def ratings():
    return {"A": 1600, "B": 1500, "C": 1500, "D": 1500}

@pytest.fixture
def matches():
    return [
        Match(1, "2024-08-16", "A", "B", 0, 1),
        Match(1, "2024-08-16", "C", "D", 2, 2),
    ]

def test_match_score():
    assert match_score(2, 0) == 1
    assert match_score(1, 1) == 0.5
    assert match_score(0, 3) == 0

def test_predict_round(ratings, matches):
    predictions = predict_round(ratings, matches)
    assert predictions == pytest.approx([0.64, 0.5], abs=0.01)

def test_play_round_updates_ratings(ratings, matches):
    new_ratings = play_round(ratings, matches)
    assert new_ratings["A"] == pytest.approx(1587.2, abs=0.01)
    assert new_ratings["B"] == pytest.approx(1512.8, abs=0.01)
    assert new_ratings["C"] == pytest.approx(1500)
    assert new_ratings["D"] == pytest.approx(1500)

def test_play_round_keeps_input_unchanged(ratings, matches):
    play_round(ratings, matches)
    assert ratings == {"A": 1600, "B": 1500, "C": 1500, "D": 1500}

def test_new_teams_start_at_1500():
    matches = [Match(1, "2024-08-16", "A", "B", 1, 0)]
    new_ratings = play_round({}, matches)
    assert new_ratings["A"] == pytest.approx(1510)
    assert new_ratings["B"] == pytest.approx(1490)