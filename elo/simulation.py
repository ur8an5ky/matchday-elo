from elo.rating import expected_score, update_ratings

INITIAL_RATING = 1500

def match_score(home_goals, away_goals):
    if home_goals < away_goals:
        return 0.0
    elif home_goals == away_goals:
        return 0.5
    else:
        return 1.0

def predict_round(ratings, matches):
    predictions = []
    for match in matches:
        home_rating = ratings.get(match.home_team, INITIAL_RATING)
        away_rating = ratings.get(match.away_team, INITIAL_RATING)
        predictions.append(expected_score(home_rating, away_rating))

    return predictions

def play_round(ratings, matches):
    new_ratings = dict(ratings)
    for match in matches:
        home_rating = ratings.get(match.home_team, INITIAL_RATING)
        away_rating = ratings.get(match.away_team, INITIAL_RATING)
        score = match_score(match.home_goals, match.away_goals)

        new_home, new_away = update_ratings(home_rating, away_rating, score)
        new_ratings[match.home_team] = new_home
        new_ratings[match.away_team] = new_away

    return new_ratings

def simulate_season(rounds):
    ratings = {}
    for matches in rounds.values():
        ratings = play_round(ratings, matches)

    return ratings