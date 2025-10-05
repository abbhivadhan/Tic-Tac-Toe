import tkinter as tk
from tkinter import messagebox
import random
import threading
import pygame
pygame.mixer.init()

def play_sound(file):
    try:
        pygame.mixer.music.load(file)
        pygame.mixer.music.play()
    except:
        pass


# Main window
root = tk.Tk()
root.title("🎮Tic Tac Toe - AI Game")
root.geometry("400x350")
root.configure(bg="#1e1e2f")

# Game variables
board = [" " for _ in range(9)]
buttons = []
ai_difficulty = tk.StringVar(value="Medium")
player_score = 0
ai_score = 0
rounds_to_win = 3
score_label = None

# Game logic
def check_winner(b, player):
    wins = [[0,1,2],[3,4,5],[6,7,8],
            [0,3,6],[1,4,7],[2,5,8],
            [0,4,8],[2,4,6]]
    return any(all(b[i] == player for i in w) for w in wins)

def is_draw(b):
    return all(s != " " for s in b)

def minimax(b, is_max):
    if check_winner(b, "O"):
        return 1
    elif check_winner(b, "X"):
        return -1
    elif is_draw(b):
        return 0

    if is_max:
        best = -float("inf")
        for i in range(9):
            if b[i] == " ":
                b[i] = "O"
                score = minimax(b, False)
                b[i] = " "
                best = max(score, best)
        return best
    else:
        best = float("inf")
        for i in range(9):
            if b[i] == " ":
                b[i] = "X"
                score = minimax(b, True)
                b[i] = " "
                best = min(score, best)
        return best

def get_best_move():
    best_score = -float("inf")
    best_move = None
    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(board, False)
            board[i] = " "
            if score > best_score:
                best_score = score
                best_move = i
    return best_move

def ai_move():
    level = ai_difficulty.get()
    move = None

    if level == "Easy":
        move = random.choice([i for i in range(9) if board[i] == " "])
    elif level == "Medium":
        if random.random() < 0.5:
            move = random.choice([i for i in range(9) if board[i] == " "])
        else:
            move = get_best_move()
    elif level == "Hard":
        move = get_best_move()

    if move is not None:
        make_move(move, "O")

def on_click(i):
    if board[i] == " " and not check_winner(board, "X") and not check_winner(board, "O"):
        make_move(i, "X")
        if not check_winner(board, "X") and not is_draw(board):
            root.after(400, ai_move)

def make_move(i, player):
    global player_score, ai_score

    board[i] = player
    buttons[i].config(text=player, state="disabled", disabledforeground="#222" if player == "X" else "#006400")
    play_sound("click.mp3")

    if check_winner(board, player):
        play_sound("win.wav")
        if player == "X":
            player_score += 1
        else:
            ai_score += 1
        update_score_label()

        if player_score == rounds_to_win or ai_score == rounds_to_win:
            winner = "Player(X)" if player_score > ai_score else "AI"
            messagebox.showinfo("🏆 Series Over", f"{winner} wins the best of 3!")
            player_score = 0
            ai_score = 0
            update_score_label()
        else:
            messagebox.showinfo("Round Over", f"{player} wins the round!")
        disable_all()

    elif is_draw(board):
        play_sound("draw.wav")
        messagebox.showinfo("Round Over", "It's a draw!")
        disable_all()

def disable_all():
    for btn in buttons:
        btn.config(state="disabled")

def reset_game():
    global board
    board = [" " for _ in range(9)]
    for btn in buttons:
        btn.config(text=" ", state="normal")

def update_score_label():
    score_label.config(text=f"{player_score}-{ai_score}")

# UI layout
score_label = tk.Label(root, text="0-0", font=("Arial", 16, "bold"), bg="white", fg="#000000")
score_label.pack(pady=10)

frame = tk.Frame(root, bg="#1e1e2f")
frame.pack()

for i in range(9):
    btn = tk.Button(frame, text=" ", font=('Arial', 28, 'bold'), width=4, height=2,
                    bg="#1e1e2f", activebackground="#1e1e2f",
                    command=lambda i=i: on_click(i))
    btn.grid(row=i//3, column=i%3, padx=4, pady=4)
    buttons.append(btn)

ctrl_frame = tk.Frame(root, bg="#1e1e2f")
ctrl_frame.pack(pady=10)

tk.Label(ctrl_frame, text="AI Difficulty:", font=("Arial", 12), bg="white", fg="#000000").pack(side="left", padx=5)
tk.OptionMenu(ctrl_frame, ai_difficulty, "Easy", "Medium", "Hard").pack(side="left")

tk.Button(ctrl_frame, text="Reset Game", command=reset_game, font=("Arial", 12),
          bg="#1e1e2f", fg="#000000", activebackground="#1e1e2f").pack(side="left", padx=20)

root.mainloop()
