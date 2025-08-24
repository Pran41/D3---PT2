from tkinter import*
from tkinter import messagebox

win = Tk()
win.geometry("200x200")

def msg():
    messagebox.showwarning("Alert", "Stop! Virus Found")

btn = Button(win, text="Check for Virus", command=msg)
btn.place(x=40, y=80) 

win.mainloop()