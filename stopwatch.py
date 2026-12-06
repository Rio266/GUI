from tkinter import *
from tkinter import messagebox
import time
screen = Tk()
screen.geometry("300x300")

hour = StringVar()
minute = StringVar()
second = StringVar()
hour.set("00")
minute.set("00")
second.set("00")

def Timer():
    timer = int(hour.get()) * 3600 + int(minute.get()) * 60 + int(second.get())
    while timer >= 0:
        minutes, seconds = divmod(timer, 60)
        hours = 00
        if minutes > 60:
            hours, minutes = divmod(timer, 60)
        hour.set("{00:2d}".format(hours))
        minute.set("{00:2d}".format(minutes))
        second.set("{00:2d}".format(seconds))
        screen.update()
        time.sleep(1)
        if timer == 00:
            messagebox.showinfo("Stopwatch", message = "Countdown is complete")
        timer -= 1
hour_box = Entry(screen, textvariable = hour, width = 6)
hour_box.place(x = 80, y = 30)

minute_box = Entry(screen, textvariable = minute, width = 6)
minute_box.place(x = 130, y = 30)

second_box = Entry(screen, textvariable = second, width = 6)
second_box.place(x = 180, y = 30)

button = Button(screen, text = "Start the Timer", command = Timer, width = 19)
button.place(x = 80, y = 70)

mainloop()