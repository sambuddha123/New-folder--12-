from tkinter import *
from tkinter import messagebox

root = Tk()
root.geometry("200x200")

def msg():
    messagebox.showwarning("alert", "something is SUS")

b1=Button(root, text="click me", command=msg)
b1.place(x=40, y=80)

def msg1():
    messagebox.showerror("error"," something is wrong")

b2=Button(root, text="click me", command=msg1)
b2.place(x=120, y=80)

def msg2():
    messagebox.showinfo("info", "info")

b3=Button(root, text="click me", command=msg2)
b3.place(x=80, y=120)


root.mainloop()