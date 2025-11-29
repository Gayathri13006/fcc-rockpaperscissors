# RPS_game.py

def player(prev_play, opponent_history=[]):
    return "R"

def quincy(prev_play, opponent_history=[]):
    quincy_moves = ["R", "P", "S", "P", "S"]
    return quincy_moves[len(opponent_history) % len(quincy_moves)]

def mrugesh(prev_play, opponent_history=[]):
    if prev_play:
        opponent_history.append(prev_play)
    guess = "R"
    if len(opponent_history) > 2:
        guess = opponent_history[-1]
    return guess

def abbey(prev_play, opponent_history=[]):
    if prev_play:
        opponent_history.append(prev_play)
    if len(opponent_history) == 0:
        return "P"
    return opponent_history[-1]

def kris(prev_play, opponent_history=[]):
    if prev_play:
        opponent_history.append(prev_play)
    # Kris predicts based on your last move
    if not opponent_history:
        return "R"
    return opponent_history[-1]

def play(player1, player2, num_games, verbose=False):
    p1_history = []
    p2_history = []
    p1_prev = ""
    p2_prev = ""

    for _ in range(num_games):
        p1_move = player1(p2_prev)
        p2_move = player2(p1_prev)

        p1_history.append(p1_move)
        p2_history.append(p2_move)

        p1_prev = p1_move
        p2_prev = p2_move

        if verbose:
            print(f"Player 1: {p1_move}  Player 2: {p2_move}")

    p1_wins = sum([(p1 == "R" and p2 == "S") or
                   (p1 == "P" and p2 == "R") or
                   (p1 == "S" and p2 == "P")
                   for p1, p2 in zip(p1_history, p2_history)])

    p2_wins = num_games - p1_wins
    return {"p1_wins": p1_wins, "p2_wins": p2_wins}
