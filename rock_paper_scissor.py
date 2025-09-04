import tkinter as tk
import random

# Colors for choices
COLOR_MAP = {
    'rock': '#FF6666',
    'paper': '#66FF66',
    'scissors': '#6699FF'
}

choices = ['rock', 'paper', 'scissors']
score = {'User': 0, 'Computer': 0}

def get_winner(user, comp):
    if user == comp:
        return 'Tie'
    elif (user == 'rock' and comp == 'scissors') or \
         (user == 'scissors' and comp == 'paper') or \
         (user == 'paper' and comp == 'rock'):
        return 'User'
    else:
        return 'Computer'

def play(user_choice):
    comp_choice = random.choice(choices)
    winner = get_winner(user_choice, comp_choice)
    if winner == 'User':
        score['User'] += 1
        result = "You win!"
        result_color = "#33CC33"
    elif winner == 'Computer':
        score['Computer'] += 1
        result = "Computer wins!"
        result_color = "#FF3333"
    else:
        result = "It's a tie!"
        result_color = "#FFCC00"
    user_label.config(text=f"Your choice: {user_choice}", bg=COLOR_MAP[user_choice])
    comp_label.config(text=f"Computer's choice: {comp_choice}", bg=COLOR_MAP[comp_choice])
    result_label.config(text=result, fg=result_color)
    score_label.config(text=f"Score - You: {score['User']} | Computer: {score['Computer']}")

def reset_game():
    score['User'] = 0
    score['Computer'] = 0
    user_label.config(text="Your choice: ", bg="#F0F0F0")
    comp_label.config(text="Computer's choice: ", bg="#F0F0F0")
    result_label.config(text="", fg="#000000")
    score_label.config(text=f"Score - You: 0 | Computer: 0")

root = tk.Tk()
root.title("Rock Paper Scissors")
root.geometry("400x350")
root.configure(bg="#222244")

title_label = tk.Label(root, text="Rock Paper Scissors", font=("Arial", 20, "bold"), bg="#222244", fg="#FFFFFF")
title_label.pack(pady=10)

user_label = tk.Label(root, text="Your choice: ", font=("Arial", 14), bg="#F0F0F0", width=25)
user_label.pack(pady=5)

comp_label = tk.Label(root, text="Computer's choice: ", font=("Arial", 14), bg="#F0F0F0", width=25)
comp_label.pack(pady=5)

result_label = tk.Label(root, text="", font=("Arial", 16, "bold"), bg="#222244")
result_label.pack(pady=10)

score_label = tk.Label(root, text="Score - You: 0 | Computer: 0", font=("Arial", 12), bg="#222244", fg="#FFFF99")
score_label.pack(pady=5)

button_frame = tk.Frame(root, bg="#222244")
button_frame.pack(pady=10)

for choice in choices:
    btn = tk.Button(
        button_frame, text=choice.capitalize(),
        font=("Arial", 14, "bold"),
        bg=COLOR_MAP[choice], fg="#222244",
        width=10, height=2,
        command=lambda c=choice: play(c)
    )
    btn.pack(side=tk.LEFT, padx=10)

reset_btn = tk.Button(root, text="Reset", font=("Arial", 12), bg="#CCCCCC", command=reset_game)
reset_btn.pack(pady=10)

root.mainloop()