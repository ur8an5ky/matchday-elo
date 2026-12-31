import pytest
from elo.evaluation import home_win_rate, pick_winner, prediction_accuracy
from elo.matches import Match

def test_pick_winner():
    assert pick_winner(0.64) == 1
    assert pick_winner(0.5) == 1
    assert pick_winner(0.3) == 0

def test_accuracy_uses_previous_rounds():
    rounds = {
        1: [Match(1, "2024-08-16", "A", "B", 1, 0)],
        2: [Match(2, "2024-08-23", "B", "A", 0, 1)],
    }
    assert prediction_accuracy(rounds) == 1.0

def test_season_accuracy(rounds):
    assert prediction_accuracy(rounds) == pytest.approx(193 / 380)

def test_home_win_rate(rounds):
    assert home_win_rate(rounds) == pytest.approx(155 / 380)