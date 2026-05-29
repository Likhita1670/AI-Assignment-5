import random
import math

# Tic Tac Toe

class TicTacToe:

    def __init__(self):
        self.board = [" "] * 9

    def display(self):
        print()
        for i in range(0, 9, 3):
            print(f" {self.board[i]} | {self.board[i+1]} | {self.board[i+2]} ")
            if i < 6:
                print("-----------")
        print()

    def available_moves(self):
        return [i for i in range(9) if self.board[i] == " "]

    def make_move(self, move, player):
        self.board[move] = player

    def undo_move(self, move):
        self.board[move] = " "

    def winner(self):

        wins = [
            [0,1,2],[3,4,5],[6,7,8],
            [0,3,6],[1,4,7],[2,5,8],
            [0,4,8],[2,4,6]
        ]

        for a,b,c in wins:
            if self.board[a] != " " and \
               self.board[a] == self.board[b] == self.board[c]:
                return self.board[a]

        return None

    def is_full(self):
        return " " not in self.board

    def terminal(self):
        return self.winner() is not None or self.is_full()

# Minimax

def minimax(game, maximizing, ai):

    winner = game.winner()

    if winner == ai:
        return 1

    if winner is not None:
        return -1

    if game.is_full():
        return 0

    human = "O" if ai == "X" else "X"

    if maximizing:

        best = -999

        for move in game.available_moves():

            game.make_move(move, ai)

            score = minimax(game, False, ai)

            game.undo_move(move)

            best = max(best, score)

        return best

    else:

        best = 999

        for move in game.available_moves():

            game.make_move(move, human)

            score = minimax(game, True, ai)

            game.undo_move(move)

            best = min(best, score)

        return best


def minimax_move(game, ai):

    best_score = -999
    best_move = None

    for move in game.available_moves():

        game.make_move(move, ai)

        score = minimax(game, False, ai)

        game.undo_move(move)

        if score > best_score:
            best_score = score
            best_move = move

    return best_move

# Alpha-Beta Pruning

def alpha_beta(game, maximizing, ai, alpha, beta):

    winner = game.winner()

    if winner == ai:
        return 1

    if winner is not None:
        return -1

    if game.is_full():
        return 0

    human = "O" if ai == "X" else "X"

    if maximizing:

        value = -999

        for move in game.available_moves():

            game.make_move(move, ai)

            value = max(
                value,
                alpha_beta(game, False, ai, alpha, beta)
            )

            game.undo_move(move)

            alpha = max(alpha, value)

            if alpha >= beta:
                break

        return value

    else:

        value = 999

        for move in game.available_moves():

            game.make_move(move, human)

            value = min(
                value,
                alpha_beta(game, True, ai, alpha, beta)
            )

            game.undo_move(move)

            beta = min(beta, value)

            if alpha >= beta:
                break

        return value


def alpha_beta_move(game, ai):

    best_score = -999
    best_move = None

    for move in game.available_moves():

        game.make_move(move, ai)

        score = alpha_beta(
            game,
            False,
            ai,
            -999,
            999
        )

        game.undo_move(move)

        if score > best_score:
            best_score = score
            best_move = move

    return best_move

# Heuristic Alpha-Beta Search

def heuristic(game, ai):

    human = "O" if ai == "X" else "X"

    score = 0

    for cell in game.board:
        if cell == ai:
            score += 1
        elif cell == human:
            score -= 1

    return score


def heuristic_ab(
    game,
    depth,
    maximizing,
    ai,
    alpha,
    beta
):

    winner = game.winner()

    if winner == ai:
        return 100

    if winner is not None:
        return -100

    if game.is_full():
        return 0

    if depth == 0:
        return heuristic(game, ai)

    human = "O" if ai == "X" else "X"

    if maximizing:

        value = -999

        for move in game.available_moves():

            game.make_move(move, ai)

            value = max(
                value,
                heuristic_ab(
                    game,
                    depth - 1,
                    False,
                    ai,
                    alpha,
                    beta
                )
            )

            game.undo_move(move)

            alpha = max(alpha, value)

            if alpha >= beta:
                break

        return value

    else:

        value = 999

        for move in game.available_moves():

            game.make_move(move, human)

            value = min(
                value,
                heuristic_ab(
                    game,
                    depth - 1,
                    True,
                    ai,
                    alpha,
                    beta
                )
            )

            game.undo_move(move)

            beta = min(beta, value)

            if alpha >= beta:
                break

        return value


def heuristic_move(game, ai):

    best_score = -999
    best_move = None

    for move in game.available_moves():

        game.make_move(move, ai)

        score = heuristic_ab(
            game,
            4,
            False,
            ai,
            -999,
            999
        )

        game.undo_move(move)

        if score > best_score:
            best_score = score
            best_move = move

    return best_move

# Monte Carlo Tree Search

def random_playout(board, player):

    temp = board.board[:]

    current = player

    while True:

        winner = board.winner()

        if winner:
            board.board = temp
            return winner

        if board.is_full():
            board.board = temp
            return None

        move = random.choice(
            board.available_moves()
        )

        board.make_move(move, current)

        current = "O" if current == "X" else "X"


def monte_carlo_move(game, ai, simulations=1000):

    best_move = None
    best_score = -1

    human = "O" if ai == "X" else "X"

    for move in game.available_moves():

        wins = 0

        for _ in range(simulations):

            temp = game.board[:]

            game.make_move(move, ai)

            result = random_playout(game, human)

            if result == ai:
                wins += 1

            game.board = temp

        if wins > best_score:
            best_score = wins
            best_move = move

    return best_move

# Main Program

print("TIC TAC TOE AI")
print()
print("1. Minimax")
print("2. Alpha-Beta")
print("3. Heuristic Alpha-Beta")
print("4. Monte Carlo Search")

choice = int(input("Choose Algorithm: "))

game = TicTacToe()

human = "X"
ai = "O"

while True:

    game.display()

    move = int(input("Enter move (0-8): "))

    if move not in game.available_moves():
        print("Invalid move")
        continue

    game.make_move(move, human)

    if game.terminal():
        break

    if choice == 1:
        ai_move = minimax_move(game, ai)

    elif choice == 2:
        ai_move = alpha_beta_move(game, ai)

    elif choice == 3:
        ai_move = heuristic_move(game, ai)

    else:
        ai_move = monte_carlo_move(game, ai)

    game.make_move(ai_move, ai)

    print("AI played:", ai_move)

    if game.terminal():
        break

game.display()

winner = game.winner()

if winner:
    print("Winner:", winner)
else:
    print("Draw")
