from elo.matches import Match
from elo.simulation import match_score, play_round, predict_round

def pick_winner(expected):
    if expected < 0.5:
        return 0
    else:
        return 1

def prediction_accuracy(rounds):
    ratings = {}
    correct = 0
    total = 0
    for matches in rounds.values():
        predictions = predict_round(ratings, matches)
        for expected, match in zip(predictions, matches):
            actual = match_score(match.home_goals, match.away_goals)
            if pick_winner(expected) == actual:
                correct += 1
            total += 1
        ratings = play_round(ratings, matches)

    return correct/total

def home_win_rate(rounds):
    home_wins = 0
    total = 0
    for matches in rounds.values():
        for match in matches:
            if match_score(match.home_goals, match.away_goals) == 1:
                home_wins += 1
            total += 1

    return home_wins / total