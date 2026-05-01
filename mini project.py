import tkinter as tk
from tkinter import messagebox
from datetime import datetime

saved_message = ""
saved_time = ""

# ---------------- CREATE CAPSULE ----------------
def create_capsule():
    global saved_message, saved_time

    message = entry_message.get()
    unlock_time = entry_time.get()

    if message == "" or unlock_time == "":
        messagebox.showerror("Error", "Please fill all fields")
        return

    saved_message = message
    saved_time = unlock_time

    # message disappears
    entry_message.delete(0, tk.END)
    entry_time.delete(0, tk.END)

    status_label.config(text=" Capsule Locked!", fg="green")

    update_countdown()  # start countdown

# ---------------- OPEN CAPSULE ----------------
def open_capsule():
    if saved_time == "":
        messagebox.showerror("Error", "Create capsule first!")
        return

    unlock_time = datetime.strptime(saved_time, "%Y-%m-%d %H:%M:%S")
    current_time = datetime.now()

    if current_time < unlock_time:
        messagebox.showinfo("Locked", "Still locked! Wait a bit")
    else:
        messagebox.showinfo("Message", saved_message)

# ---------------- COUNTDOWN ----------------
def update_countdown():
    if saved_time == "":
        return

    unlock_time = datetime.strptime(saved_time, "%Y-%m-%d %H:%M:%S")
    current_time = datetime.now()

    if current_time < unlock_time:
        rem = unlock_time - current_time
        countdown_label.config(text=f" Time Left: {str(rem).split('.')[0]}")
        root.after(1000, update_countdown)
    else:
        countdown_label.config(text=" Time Reached!")

# ---------------- UI ----------------
root = tk.Tk()
root.title("Digital Time Capsule")
root.geometry("350x350")

tk.Label(root, text="Digital Time Capsule", font=("Arial", 14)).pack(pady=10)

tk.Label(root, text="Enter Message").pack()
entry_message = tk.Entry(root, width=30)
entry_message.pack()

tk.Label(root, text="Unlock Time (YYYY-MM-DD HH:MM:SS)").pack()
entry_time = tk.Entry(root, width=30)
entry_time.pack()

# Status label
status_label = tk.Label(root, text="", fg="green")
status_label.pack(pady=5)

# Countdown label
countdown_label = tk.Label(root, text="", fg="purple")
countdown_label.pack(pady=5)

tk.Button(root, text="Create", command=create_capsule).pack(pady=10)
tk.Button(root, text="Open", command=open_capsule).pack()

root.mainloop()
