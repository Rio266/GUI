from tkinter import *
from time import strftime
screen = Tk()
screen.geometry("300x100")

def get_time():
    time_variable = strftime("%H %M %S %p")
    time_label.config(text = time_variable)
    time_label.after(1000, get_time)
time_label = Label(screen)
time_label.place(x = 20, y = 20)
get_time()
mainloop()