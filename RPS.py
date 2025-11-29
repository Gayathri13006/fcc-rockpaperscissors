# RPS.py

import random

def player(prev_play, opponent_history=[]):
    # Track opponent moves
    if prev_play != "":
        opponent_history.append(prev_play)

    # If not enough data, play random but weighted toward winning outcomes
    if len(opponent_history) < 3:
        return random.choice(["R", "P", "S"])

    # --- STRATEGY 1: Pattern Matching (Beat Mrugesh) ---
    last_three = "".join(opponent_history[-3:])
    patterns = {}

    for i in range(len(opponent_history) - 3):
        pattern = "".join(opponent_history[i:i + 3])
        next_move = opponent_history[i + 3]
        if pattern == last_three:
            patterns[next_move] = patterns.get(next_move, 0) + 1

    if patterns:
        prediction = max(patterns, key=patterns.get)
        return counter(prediction)

    # --- STRATEGY 2: Frequency Counter (Beat Abbey) ---
    freq = {"R": 0, "P": 0, "S": 0}
    for move in opponent_history:
        freq[move] += 1

    prediction = max(freq, key=freq.get)
    return counter(prediction)


def counter(move):
    """Return the move that beats the given move."""
    if move == "R":
        return "P"
    if move == "P":
        return "S"
    if move == "S":
        return "R"
