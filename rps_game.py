from tkinter import *
import random
screen = Tk()
screen.geometry("600x300")
title_label = Label(screen, text = "Rock, Paper, Scissors", font = ("Times New Roman", 20), fg = "grey")
title_label.place(x = 180, y = 8)

player_score = 0
computer_score = 0

options = ["rock", "paper", "scissors"]
def computer_choice():
    comp_choice = random.choice(options)
    return comp_choice
def player_win():
    global player_score
    player_score += 1
    win_label.config(text = "Win", fg = "green")
    playerscore_label.config(text = "Your Score:" + str(player_score))
    computerscore_label.config(text = "Computer Score:" + str(computer_score))
def computer_win():
    global computer_score
    computer_score += 1
    win_label.config(text = "Loss", fg = "red")
    playerscore_label.config(text = "Your Score:" + str(player_score))
    computerscore_label.config(text = "Computer Score:" + str(computer_score))
def draw():
    global player_score, computer_score
    player_score += 0.5
    computer_score += 0.5
    win_label.config(text = "Draw", fg = "grey")
    playerscore_label.config(text = "Your Score:" + str(player_score))
    computerscore_label.config(text = "Computer Score:" + str(computer_score))
def Game(player_input):
    computer_input = computer_choice()
    selected_label.config(text = "You Selected:" + player_input)
    computer_selected_label.config(text = "Computer Selected:" + computer_input)
    if player_input == computer_input:
        draw()
    else:
        if player_input == "rock":
            if computer_input == "paper":
                computer_win()
            else:
                player_win()
        if player_input == "paper":
            if computer_input == "rock":
                player_win()
            else:
                computer_win()
        if player_input == "scissors":
            if computer_input == "rock":
                computer_win()
            else:
                player_win()
        

win_label = Label(screen, text = "Let's begin the game...", font = ("Arial", 12), fg = "blue")
win_label.place(x = 220, y = 50)

option_label = Label(screen, text = "Your Options:", font = ("Calibri", 12), fg = "grey")
option_label.place(x = 100, y = 80)

rock_button = Button(screen, text = "Rock", command = lambda : Game("rock"), font = ("Calibri", 18), fg = "black", bg = "red")
rock_button.place(x = 180, y = 120)

paper_button = Button(screen, text = "Paper", command = lambda : Game("paper"), font = ("Calibri", 18), fg = "black", bg = "grey")
paper_button.place(x = 260, y = 120)

scissors_button = Button(screen, text = "Scissors", command = lambda : Game("scissors"), font = ("Calibri", 18), fg = "black", bg = "blue")
scissors_button.place(x = 350, y = 120)

score_label = Label(screen, text = "Score:", font = ("Calibri", 12), fg = "grey")
score_label.place(x = 100, y = 180)

selected_label = Label(screen, text = "You Selected:", font = ("Calibri", 12))
selected_label.place(x = 180, y = 200)

computer_selected_label = Label(screen, text = "Computer Selected:", font = ("Calibri", 12))
computer_selected_label.place(x = 180, y = 230)

playerscore_label = Label(screen, text = "Your Score:", font = ("Calibri", 12))
playerscore_label.place(x = 360, y = 200)

computerscore_label = Label(screen, text = "Computer Score:", font = ("Calibri", 12))
computerscore_label.place(x = 360, y = 230)

mainloop()