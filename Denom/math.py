from tkinter import *
from tkinter import messagebox
from PIL import Image,  ImageTk

root = Tk()
root.title("Denomination Counter")
root.configure(bg="light blue")
root.geometry("650x400")

upload = Image.open(r"C:\Users\satya\Desktop\Coding and python\Denom\images.jpg")
upload = upload.resize((300, 300))
image = ImageTk.PhotoImage(upload)

label = Label(root, image=image, bg="light blue")
label.place(x=180, y=20)

label1 = Label(
    root,
    text="it's calculator that only does some things",
    bg="light blue"
)
label1.place(relx=0.5, y=340, anchor=CENTER)

def msg():
    MesgBox = messagebox.showinfo(
        "Calcolating",
        "calculate denomination count"
    )
    if MesgBox == "ok":
        topwin()

button1 = Button(
    root,
    text="START WORKING",
    command=msg,
    bg="red",
    fg="purple"
)
button1.place(x=260, y=360)

def topwin():
    top = Toplevel()
    top.title("kalkolatur")
    top.configure(bg="black")
    top.geometry("600x350+50+50")

    label = Label(top, text="Enter number", bg="white")
    entry = Entry(top)

    lbl = Label(
        top,
        text="NOTES FOR DENOM",
        bg="Cyan"
    )

    l1 = Label(top, text="2000", bg="yellow")
    l2 = Label(top, text="500", bg="yellow")
    l3 = Label(top, text="100", bg="yellow")

    t1 = Entry(top)
    t2 = Entry(top)
    t3 = Entry(top)

    def calculator():
        try:
            amount = int(entry.get())

            note2000 = amount // 2000
            amount %= 2000

            note500 = amount // 500
            amount %= 500

            note100 = amount // 100

            t1.delete(0, END)
            t2.delete(0, END)
            t3.delete(0, END)

            t1.insert(END, str(note2000))
            t2.insert(END, str(note500))
            t3.insert(END, str(note100))

        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number")

    btn = Button(
        top,
        text="Calculate",
        command=calculator,
        bg="green",
        fg="orange"
    )

    label.place(x=230, y=50)
    entry.place(x=200, y=80)
    btn.place(x=240, y=120)

    lbl.place(x=140, y=170)

    l1.place(x=180, y=200)
    l2.place(x=180, y=230)
    l2.place(x=180, y=260)

    t1.place(x=270, y=200)
    t2.place(x=270, y=230)
    t3.place(x=270, y=260)

    top.mainloop()

root.mainloop()