from pathlib import Path
from elo.evaluation import home_win_rate, prediction_accuracy
from elo.matches import load_rounds
from elo.simulation import simulate_season

DATA_PATH = Path(__file__).parent.parent / "data" / "premier-league-2024-25.json"

def main():
    rounds = load_rounds(DATA_PATH)
    ratings = simulate_season(rounds)
    table = sorted(ratings.items(), key=lambda item: item[1], reverse=True)

    for position, (team, rating) in enumerate(table, start=1):
        print(f"{position:>2}. {team:<30} {rating:.1f}")

    print()
    print(f"Elo accuracy:  {prediction_accuracy(rounds):.1%}")
    print(f"Home win rate: {home_win_rate(rounds):.1%}")

if __name__ == "__main__":
    main()