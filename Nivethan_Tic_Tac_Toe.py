import random
import math

def print_board(board):
    for row in board:
        print(" | ".join(row))
        print("-" * 5)


def check_winner(board, player):
    # Check rows, columns, and diagonals for a win
    for i in range(3):
        if all([cell == player for cell in board[i]]):
            return True
        if all([board[j][i] == player for j in range(3)]):
            return True
    if board[0][0] == board[1][1] == board[2][2] == player:
        return True
    if board[0][2] == board[1][1] == board[2][0] == player:
        return True
    return False


def is_full(board):
    return all([cell != ' ' for row in board for cell in row])


def get_ai_move_easy(board):
    empty_cells = [(i, j) for i in range(3) for j in range(3) if board[i][j] == ' ']
    return random.choice(empty_cells)


def get_ai_move_medium(board):
    # Random move, but with some preference for the center
    empty_cells = [(i, j) for i in range(3) for j in range(3) if board[i][j] == ' ']
    if (1, 1) in empty_cells:
        return (1, 1)
    return random.choice(empty_cells)


def get_ai_move_hard(board):
    # Try to win or block the opponent
    empty_cells = [(i, j) for i in range(3) for j in range(3) if board[i][j] == ' ']
    for player in ['O', 'X']:
        for (i, j) in empty_cells:
            board[i][j] = player
            if check_winner(board, player):
                board[i][j] = ' '
                return (i, j)
            board[i][j] = ' '
    return random.choice(empty_cells)


def minimax(board, depth, is_maximizing):
    if check_winner(board, 'O'):
        return 1
    if check_winner(board, 'X'):
        return -1
    if is_full(board):
        return 0

    if is_maximizing:
        best_score = -math.inf
        for i in range(3):
            for j in range(3):
                if board[i][j] == ' ':
                    board[i][j] = 'O'
                    score = minimax(board, depth + 1, False)
                    board[i][j] = ' '
                    best_score = max(score, best_score)
        return best_score
    else:
        best_score = math.inf
        for i in range(3):
            for j in range(3):
                if board[i][j] == ' ':
                    board[i][j] = 'X'
                    score = minimax(board, depth + 1, True)
                    board[i][j] = ' '
                    best_score = min(score, best_score)
        return best_score


def get_ai_move_impossible(board):
    best_score = -math.inf
    best_move = None
    for i in range(3):
        for j in range(3):
            if board[i][j] == ' ':
                board[i][j] = 'O'
                score = minimax(board, 0, False)
                board[i][j] = ' '
                if score > best_score:
                    best_score = score
                    best_move = (i, j)
    return best_move if best_move else random.choice([(i, j) for i in range(3) for j in range(3) if board[i][j] == ' '])


def main():
    while True:
        # Initialize empty board
        board = [[' ' for _ in range(3)] for _ in range(3)]
        players = ['X', 'O']
        current_player = 0

        print("Welcome to Nivethan Tic Tac Toe Game!")
        mode = input("Choose game mode (bot/player): ").lower()
        game_mode = None
        if mode == 'bot':
            game_mode = input("Choose AI difficulty (easy, medium, hard, impossible): ").lower()
            if game_mode == 'impossible':
                confirm = input("Are you sure you want to challenge the Grandmaster Nivethan? (yes/no): ").lower()
                if confirm != 'yes':
                    game_mode = input("Choose AI difficulty (easy, medium, hard): ").lower()
                else:
                    print("You are challenging the GrandMaster Nivethan to a Game!")
            if game_mode == 'impossible':
                players[1] = 'Nivethan'
        print_board(board)

        while True:
            if players[current_player] == 'X' or (mode == 'player' and players[current_player] == 'O'):
                # Human player's move
                row, col = -1, -1
                while row not in range(3) or col not in range(3) or board[row][col] != ' ':
                    try:
                        move = input(f"Player {players[current_player]}: Enter your move (row and column: 1-3 1-3): ")
                        row, col = map(int, move.split())
                        row -= 1
                        col -= 1
                    except ValueError:
                        print("Invalid input. Please enter row and column as two numbers between 1 and 3.")
            else:
                # AI player's move based on difficulty level
                if game_mode == 'easy':
                    row, col = get_ai_move_easy(board)
                elif game_mode == 'medium':
                    row, col = get_ai_move_medium(board)
                elif game_mode == 'hard':
                    row, col = get_ai_move_hard(board)
                elif game_mode == 'impossible':
                    row, col = get_ai_move_impossible(board)
                else:
                    row, col = get_ai_move_easy(board)
                print(f"AI (Player {players[current_player]}) chose: {row + 1} {col + 1}")

            # Make the move
            board[row][col] = 'O' if players[current_player] == 'Nivethan' else players[current_player]
            print_board(board)

            # Check for a winner
            if check_winner(board, 'O' if players[current_player] == 'Nivethan' else players[current_player]):
                if players[current_player] == 'X' or players[current_player] == 'O':
                    print(f"Congrats Player {players[current_player]} you have Won!")
                else:
                    print(f"You lost Player X. Someday you'll get on Nivethan level.")
                if game_mode == 'impossible':
                    print("No surprise, no one can beat the Grandmaster.")
                break

            # Check for a draw
            if is_full(board):
                print("It's a draw!")
                break

            # Switch player
            current_player = 1 - current_player

        play_again = input("Do you want to play again? (yes/no): ").lower()
        if play_again != 'yes':
            print("Thanks for playing Nivethan Tic Tac Toe Game!")
            break


if __name__ == "__main__":
    main()
