import json

stats_file = "stats.json"

def load_stats(start_bankroll):
    try:
        with open(stats_file, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {"bankroll": start_bankroll, "hands": 0, "wins": 0, "losses": 0, "pushes": 0, "blackjacks": 0}

def save_stats(stats):
    with open(stats_file, "w") as f:
        json.dump(stats, f)

def record_result(stats, result):
    stats["hands"] += 1
    if result == "win":
        stats["wins"] += 1
    elif result == "loss":
        stats["losses"] += 1
    elif result == "push":
        stats["pushes"] += 1
    elif result == "blackjack":
        stats["blackjacks"] += 1