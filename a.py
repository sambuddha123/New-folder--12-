from tkinter import *
root=Tk()
root.title("hi")
root.geometry("100x100")

def handle(event):
    print(event.char)

root.bind("<Key>", handle)

def handle_click(event):
    print("\nthe button is clicked")

b1=Button(text="click")
b1.pack()

b1.bind("<Button-1>", handle_click)


root.mainloop()