import random
import tkinter as tk

# words the game can pick from
words = ["python", "laptop", "college", "mountain", "teacher"]
max_wrong = 6

# colours
BG = "#1b2150"
PANEL = "#283070"
WHITE = "#ffffff"
MUTED = "#aab2e8"
YELLOW = "#ffd23f"
GREEN = "#2ec27e"
RED = "#ff5c6c"
KEY = "#3d479c"
KEY_HOVER = "#5560c4"

secret_word = ""
guessed_letters = []
wrong_count = 0
game_over = False
wins = 0
losses = 0
keys = {}


def start_game():
    global secret_word, guessed_letters, wrong_count, game_over

    secret_word = random.choice(words)
    guessed_letters = []
    wrong_count = 0
    game_over = False

    for letter in keys:
        keys[letter].config(bg=KEY, fg=WHITE, cursor="hand2")

    message_label.config(text="Pick a letter to begin", fg=MUTED)
    draw_stand()
    draw_hearts()
    draw_tiles()


def draw_stand():
    canvas.delete("all")
    canvas.create_line(40, 215, 190, 215, width=8, fill=MUTED, capstyle="round")
    canvas.create_line(75, 215, 75, 25, width=8, fill=MUTED, capstyle="round")
    canvas.create_line(75, 25, 170, 25, width=8, fill=MUTED, capstyle="round")
    canvas.create_line(75, 60, 110, 25, width=5, fill=MUTED, capstyle="round")
    canvas.create_line(170, 25, 170, 50, width=3, fill=YELLOW)


def draw_body_part():
    if wrong_count == 1:
        canvas.create_oval(150, 50, 190, 90, width=5, outline=WHITE)
    elif wrong_count == 2:
        draw_limb(170, 90, 170, 148)
    elif wrong_count == 3:
        draw_limb(170, 105, 142, 132)
    elif wrong_count == 4:
        draw_limb(170, 105, 198, 132)
    elif wrong_count == 5:
        draw_limb(170, 148, 147, 188)
    elif wrong_count == 6:
        draw_limb(170, 148, 193, 188)


def draw_limb(x1, y1, x2, y2):
    canvas.create_line(x1, y1, x2, y2, width=5, fill=WHITE, capstyle="round")


def draw_hearts():
    hearts = ""
    for i in range(max_wrong):
        if i < max_wrong - wrong_count:
            hearts = hearts + "♥ "
        else:
            hearts = hearts + "♡ "
    hearts_label.config(text=hearts)


def draw_tiles():
    tiles.delete("all")

    size = 44
    gap = 8
    total = len(secret_word) * (size + gap) - gap
    x = (480 - total) / 2

    for letter in secret_word:
        text = ""
        colour = WHITE

        if letter in guessed_letters:
            text = letter.upper()
        elif game_over:
            # show the missed letters in red
            text = letter.upper()
            colour = RED

        tiles.create_rectangle(x, 8, x + size, 56, fill=PANEL, outline="")
        tiles.create_rectangle(x, 52, x + size, 58, fill=YELLOW, outline="")
        tiles.create_text(x + size / 2, 30, text=text, fill=colour,
                          font=("Arial", 22, "bold"))
        x = x + size + gap


def guess_letter(guess):
    global wrong_count

    if game_over or guess in guessed_letters:
        return

    guessed_letters.append(guess)

    if guess in secret_word:
        keys[guess].config(bg=GREEN, cursor="arrow")
        message_label.config(text="Nice one!", fg=GREEN)
    else:
        wrong_count = wrong_count + 1
        keys[guess].config(bg=RED, cursor="arrow")
        message_label.config(text="Not in the word", fg=RED)
        draw_body_part()
        draw_hearts()

    check_result()
    draw_tiles()


def check_result():
    won = True

    i = 0
    while i < len(secret_word):
        if secret_word[i] not in guessed_letters:
            won = False
        i = i + 1

    if won:
        end_game(True)
    elif wrong_count == max_wrong:
        end_game(False)


def end_game(won):
    global game_over, wins, losses

    game_over = True

    if won:
        wins = wins + 1
        message_label.config(text="You won! 🎉", fg=YELLOW)
    else:
        losses = losses + 1
        message_label.config(text="Game over. Try again!", fg=RED)

    score_label.config(text="Wins: " + str(wins) + "     Losses: " + str(losses))


def key_pressed(event):
    letter = event.char.lower()

    if letter in keys:
        guess_letter(letter)
    elif event.keysym == "Return" and game_over:
        start_game()


def hover_on(letter):
    if letter not in guessed_letters and not game_over:
        keys[letter].config(bg=KEY_HOVER)


def hover_off(letter):
    if letter not in guessed_letters:
        keys[letter].config(bg=KEY)


def make_key(row, letter):
    # a label is used as a button so the colours also work on Mac
    key = tk.Label(row, text=letter.upper(), width=3, pady=7, bg=KEY,
                   fg=WHITE, font=("Arial", 13, "bold"))
    key.pack(side="left", padx=3)
    key.bind("<Button-1>", lambda event: guess_letter(letter))
    key.bind("<Enter>", lambda event: hover_on(letter))
    key.bind("<Leave>", lambda event: hover_off(letter))
    keys[letter] = key


# main window
window = tk.Tk()
window.title("Hangman Game")
window.configure(bg=BG)
window.resizable(False, False)

tk.Label(window, text="HANGMAN", bg=BG, fg=YELLOW,
         font=("Arial", 26, "bold")).pack(pady=(14, 0))

score_label = tk.Label(window, text="Wins: 0     Losses: 0", bg=BG, fg=MUTED,
                       font=("Arial", 11))
score_label.pack()

canvas = tk.Canvas(window, width=240, height=230, bg=BG, highlightthickness=0)
canvas.pack(pady=5)

hearts_label = tk.Label(window, bg=BG, fg=RED, font=("Arial", 18))
hearts_label.pack()

tiles = tk.Canvas(window, width=480, height=66, bg=BG, highlightthickness=0)
tiles.pack(pady=5)

message_label = tk.Label(window, bg=BG, font=("Arial", 13, "bold"))
message_label.pack(pady=4)

for letters in ["qwertyuiop", "asdfghjkl", "zxcvbnm"]:
    row = tk.Frame(window, bg=BG)
    row.pack(pady=3, padx=16)
    for letter in letters:
        make_key(row, letter)

new_button = tk.Label(window, text="NEW GAME", bg=YELLOW, fg=BG, padx=30,
                      pady=9, cursor="hand2", font=("Arial", 12, "bold"))
new_button.pack(pady=14)
new_button.bind("<Button-1>", lambda event: start_game())

window.bind("<Key>", key_pressed)

start_game()
window.mainloop()
