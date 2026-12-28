import pytest
from elo.rating import expected_score, update_ratings

def test_equal_ratings_expect_half():
    assert expected_score(1500, 1500) == pytest.approx(0.5)

def test_favourite_wins():
    new_a, new_b = update_ratings(1600, 1500, 1)

    assert new_a == pytest.approx(1607.2, abs=0.01)
    assert new_b == pytest.approx(1492.8, abs=0.01)

def test_underdog_wins():
    new_a, new_b = update_ratings(1600, 1500, 0)

    assert new_a == pytest.approx(1587.2, abs=0.01)
    assert new_b == pytest.approx(1512.8, abs=0.01)

def test_draw():
    new_a, new_b = update_ratings(1600, 1500, 0.5)

    assert new_a == pytest.approx(1597.2, abs=0.01)
    assert new_b == pytest.approx(1502.8, abs=0.01)

def test_rating_sum_is_unchanged():
    new_a, new_b = update_ratings(1600, 1500, 0)

    assert new_a+new_b == pytest.approx(3100)