from tkinter import*

root = Tk()
root.title("Login App")
root.geometry("400x400")
root.configure(bg="#dceeff")

frame = Frame(root, bg="white", relief=RIDGE, borderwidth=3)
frame.place(x=30, y=30, width=340, height=330)

Label(frame, text="Create Account",
      font=("Arial", 20, "bold"),
      bg="white", fg="#2455a4").place(x=80, y=15)

Label(frame, text="Full Name", bg="white").place(x=20, y=75)
name_entry = Entry(frame)
name_entry.place(x=130, y=75)

Label(frame, text="Email Id", bg="white").place(x=20, y=115)
email_entry = Entry(frame)
email_entry.place(x=130, y=115)

Label(frame, text="Password", bg="white").place(x=20, y=155)
pass_entry = Entry(frame, show="*")
pass_entry.place(x=130, y=155)

textbox = Text(frame, height=4, width=35)
textbox.place(x=15, y=215)

def display():
    name = name_entry.get()
    email = email_entry.get()
    textbox.delete("1.0", END)
    textbox.insert(END, f"Hey {name}!\nEmail: {email}\nAccount Created!")

Button(frame, text="Create Account",
       command="display", bg="#2455a4",
       fg="white").place(x=125, y=185)

root.mainloop()
