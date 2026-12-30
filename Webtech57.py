from tkinter import*

root = Tk()
root.title("Number Pad")
root.geometry("250x300")
root.configure(bg="#dceeff")

nums = [
    ["1", "2", "3"],
    ["4", "5", "6"],
    ["7", "8", "9"],
    ["*", "0", "#"]
]

for i in range(4):
    root.columnconfigure(i, weight=1)
    root.rowconfigure(i, weight=1)

    for j in range(3):
        frame = Frame(root, relief=SUNKEN, borderwidth=2)
        frame.grid(row=i, column=j, padx=5, pady=5)

        Label(frame, text=nums[i][j],
              font=("Arial", 20, "bold"),
              fg="#2455a4").pack(padx=15, pady=10)

root.mainloop()
