from tkinter import *

root = Tk()
root.geometry("400x300")
root.title("Thingy")

def topwin():
    top = Toplevel()
    top.geometry("180x100")
    top.title("hi glass")

    l2 = Label(top, text="This hi glass")
    l2.pack()

    top.mainloop()

l = Label(root, text="This lo glass")
btn = Button(root, text="ooooohhh clicky button", command=topwin)

l.pack()
btn.pack()

root.mainloop()