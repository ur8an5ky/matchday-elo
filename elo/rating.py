K_FACTOR = 20

def expected_score(rating_a, rating_b):
    E = 1/(1+10**((rating_b - rating_a)/400))
    return E

def update_ratings(rating_a, rating_b, score_a, k = K_FACTOR):
    expected_a = expected_score(rating_a, rating_b)
    change = k * (score_a - expected_a)

    new_a = rating_a + change
    new_b = rating_b - change
    return new_a, new_b