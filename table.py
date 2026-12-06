from tkinter import *
from tkinter.ttk import *
screen = Tk()
screen.geometry("600x660")

a = IntVar()
b = IntVar()

def Calculate():
    tables = ""
    for i in range(b.get() + 1):
        tables += str(a.get()) + "*" + str(i) + "=" + str(a.get() * i) + "\n"
        table = Label(screen, text = tables)
        table.place(x = 50, y = 140)

number_a = Combobox(screen, textvariable = a)
number_a["values"] = list(range(1, 101))
number_a.place(x = 50, y = 30)

number_b = Radiobutton(screen, text = "10", variable = b, value = 10)
number_c = Radiobutton(screen, text = "20", variable = b, value = 20)
number_d = Radiobutton(screen, text = "30", variable = b, value = 30)

b.set(10)
number_b.place(x = 360, y = 30)
number_c.place(x = 360, y = 60)
number_d.place(x = 360, y = 90)

button = Button(screen, text = "Calculate", command = Calculate)
button.place(x = 50, y = 90)

mainloop()