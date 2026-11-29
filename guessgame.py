from tkinter import *
from tkinter import messagebox
import random
screen = Tk()
screen.geometry("600x400")
answer = random.randint(1, 50)

def Name():
    global name
    name = name_entrybox.get()
    messagebox.showinfo("Information", "Hello, " +str(name) + ". I am thinking of a number from 1 to 100.")

def Submit():
    guess = int(answer_entrybox.get())
    if guess < answer:
        messagebox.showerror("Guess", "Your guess was too low. Try again.")
    elif guess > answer:
        messagebox.showwarning("Guess", "Your guess was too high. Try again.")
    else:
        messagebox.showinfo("Guess", "Congratulations " +str(name) + ". Your guess was right.")

introduction_label = Label(screen, text = "Welcome to our game!", fg = "grey", font = ("Calibri", 20))
introduction_label.place(x = 180, y = 20)

name_label = Label(screen, text = "What is your name?", font = ("Calibri", 12))
name_label.place(x = 50, y = 90)
name_entrybox = Entry(screen)
name_entrybox.place(x = 50, y = 120)
ok_button = Button(screen, text = "Ok", command = Name)
ok_button.place(x = 200, y = 120)

question_label = Label(screen, text = "Take a guess", font = ("Calibri", 12))
question_label.place(x = 50, y = 180)
answer_entrybox = Entry(screen)
answer_entrybox.place(x = 50, y = 210)
submit_button = Button(screen, text = "Submit", command = Submit)
submit_button.place(x = 200, y = 210)
mainloop()