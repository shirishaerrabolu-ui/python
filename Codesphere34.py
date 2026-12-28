
import tkinter as tk

def check_in():
    name = entry.get()

    output.delete("1.0", tk.END)
    output.insert(tk.END, f"Welcome, {name}!\n")
    output.insert(tk.END, "Thank you for joining our workshop.\n")
    output.insert(tk.END, "Workshop Date: 28 December 2026")

root = tk.Tk()
root.title("Workshop Participant Greeting")
root.geometry("450x350")
root.configure(bg="lightblue")

tk.Label(root, text="Workshop Greeting",
         font=("Arial", 20, "bold"), bg="lightblue").pack(pady=15)

tk.Label(root, text="Enter your name:",
         font=("Arial", 12), bg="lightblue").pack()

entry = tk.Entry(root, font=("Arial", 12))
entry.pack(pady=10)

tk.Button(root, text="Check In", command=check_in,
          bg="green", fg="white").pack(pady=10)

output = tk.Text(root, height=5, width=40, font=("Arial", 11))
output.pack(pady=10)

root.mainloop()
