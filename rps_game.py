from tkinter import *
import random
screen = Tk()
screen.geometry("600x300")
title_label = Label(screen, text = "Rock, Paper, Scissors", font = ("Times New Roman", 20), fg = "grey")
title_label.place(x = 180, y = 8)

options = ["rock", "paper", "scissors"]
def computer_choice():
    comp_choice = random.choice(options)
    return comp_choice
def Game():
    
win_label = Label(screen, text = "Let's begin the game...", font = ("Arial", 12), fg = "green")
win_label.place(x = 220, y = 50)

option_label = Label(screen, text = "Your Options:", font = ("Calibri", 12), fg = "grey")
option_label.place(x = 100, y = 80)

rock_button = Button(screen, text = "Rock", command = Game, font = ("Calibri", 18), fg = "black", bg = "red")
rock_button.place(x = 180, y = 120)

paper_button = Button(screen, text = "Paper", command = Game, font = ("Calibri", 18), fg = "black", bg = "grey")
paper_button.place(x = 260, y = 120)

scissors_button = Button(screen, text = "Scissors", command = Game, font = ("Calibri", 18), fg = "black", bg = "blue")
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