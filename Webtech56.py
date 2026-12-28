
from tkinter import *
from datetime import date

root = Tk()
root.title("Welcome App")
root.geometry("400x400")
root.configure(bg="#DCEEFF")

lbl = Label(root, text="Hey There!", fg="white", bg="#1261A0",
            font=("Arial", 18, "bold"))
lbl.pack(pady=10)

name_lbl = Label(root, text="Enter your full name:", bg="#DCEEFF")
name_lbl.pack()

name_entry = Entry(root)
name_entry.pack(pady=10)

text_box = Text(height=5, width=35)
text_box.pack(pady=10)

def display():
    name=name_entry.get()
    text_box.delete("1.0", END)
    text_box.insert(END, "Hello " + name + "!\n")
    text_box.insert(END, "Welcome to our app!\n")
    text_box.insert(END, str(date.today()))

btn = Button(root, text="begin", command=display,
             bg="#1261A0", fg="white")
btn.pack(pady=10)

root.mainloop()
    