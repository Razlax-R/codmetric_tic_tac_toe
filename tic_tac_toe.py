import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Tic Tac Toe")
root.geometry("400x500")

buttons = []
game_over = False


# Greeting
greeting = tk.Label(
    root,
    text="Welcome to Tic Tac Toe - Play against AI 🤖",
    font=("Arial", 14)
)
greeting.grid(row=0, column=0, columnspan=3, pady=10)


# Status label
status_label = tk.Label(
    root,
    text="Your Turn (X)",
    font=("Arial", 12)
)
status_label.grid(row=1, column=0, columnspan=3)


def place_x(clicked_button):
    global game_over

    if game_over:
        return

    if clicked_button["text"] == "":

        clicked_button["text"] = "X"

        check_winner()

        if not game_over:
            status_label.config(
                text="Computer is thinking..."
            )

            root.after(800, computer)


def check_winner():
    global game_over

    winning_combinations = [
        [0,1,2],
        [3,4,5],
        [6,7,8],

        [0,3,6],
        [1,4,7],
        [2,5,8],

        [0,4,8],
        [2,4,6]
    ]

    for combo in winning_combinations:

        # Player wins
        if (
            buttons[combo[0]]["text"] == "X"
            and buttons[combo[1]]["text"] == "X"
            and buttons[combo[2]]["text"] == "X"
        ):

            game_over = True
            status_label.config(text="Game Over")

            play_again = messagebox.askyesno(
                "Game Over",
                "Player Wins!\n\nPlay Again?"
            )

            if play_again:
                reset_board()

            return


        # Bot wins
        elif (
            buttons[combo[0]]["text"] == "O"
            and buttons[combo[1]]["text"] == "O"
            and buttons[combo[2]]["text"] == "O"
        ):

            game_over = True
            status_label.config(text="Game Over")

            play_again = messagebox.askyesno(
                "Game Over",
                "Bot Wins!\n\nPlay Again?"
            )

            if play_again:
                reset_board()

            return


    # Draw
    if all(button["text"] != "" for button in buttons):

        game_over = True
        status_label.config(text="Game Over")

        play_again = messagebox.askyesno(
            "Game Over",
            "Draw!\n\nPlay Again?"
        )

        if play_again:
            reset_board()

        return


def reset_board():
    global game_over

    game_over = False

    for button in buttons:
        button["text"] = ""

    status_label.config(
        text="Your Turn (X)"
    )


# -------------------
# Minimax Functions
# -------------------

def get_board():
    return [button["text"] for button in buttons]


def is_winner(board, player):

    winning_combinations = [
        [0,1,2],
        [3,4,5],
        [6,7,8],

        [0,3,6],
        [1,4,7],
        [2,5,8],

        [0,4,8],
        [2,4,6]
    ]

    for combo in winning_combinations:

        if (
            board[combo[0]] == player and
            board[combo[1]] == player and
            board[combo[2]] == player
        ):
            return True

    return False


def minimax(board, is_maximizing):

    if is_winner(board, "O"):
        return 1

    if is_winner(board, "X"):
        return -1

    if "" not in board:
        return 0


    if is_maximizing:

        best_score = -999

        for i in range(9):

            if board[i] == "":
                board[i] = "O"

                score = minimax(
                    board,
                    False
                )

                board[i] = ""

                best_score = max(
                    score,
                    best_score
                )

        return best_score

    else:

        best_score = 999

        for i in range(9):

            if board[i] == "":
                board[i] = "X"

                score = minimax(
                    board,
                    True
                )

                board[i] = ""

                best_score = min(
                    score,
                    best_score
                )

        return best_score


def best_move():

    board = get_board()

    best_score = -999
    move = None

    for i in range(9):

        if board[i] == "":

            board[i] = "O"

            score = minimax(
                board,
                False
            )

            board[i] = ""

            if score > best_score:

                best_score = score
                move = i

    return move


def computer():

    global game_over

    if game_over:
        return

    move = best_move()

    if move is not None:
        buttons[move]["text"] = "O"

    check_winner()

    if not game_over:
        status_label.config(
            text="Your Turn (X)"
        )


# Create Board

for row in range(3):

    for column in range(3):

        button = tk.Button(
            root,
            text="",
            width=8,
            height=4,
            font=("Arial",20)
        )

        button.config(
            command=lambda b=button: place_x(b)
        )

        buttons.append(button)

        button.grid(
            row=row+2,
            column=column
        )


root.mainloop()