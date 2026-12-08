import os
import sqlite3
import sys
import tkinter as tk
from tkinter import messagebox

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "ace_college.db")


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS std (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            course TEXT NOT NULL
        )
        """
    )
    conn.commit()
    return conn


def go_home():
    root.destroy()
    os.system(f'"{sys.executable}" "{os.path.join(BASE_DIR, "std_home.py")}"')


def search_std():
    raw_id = entry_id.get().strip()
    if not raw_id.isdigit():
        messagebox.showwarning("Invalid Input", "Please enter a valid numeric Student ID.")
        return

    student_id = int(raw_id)
    try:
        with get_connection() as conn:
            cur = conn.cursor()
            cur.execute("SELECT id, name, course FROM std WHERE id = ?", (student_id,))
            row = cur.fetchone()

        if row:
            result_label.config(
                text=f"Found -> ID: {row[0]} | Name: {row[1]} | Course: {row[2]}",
                fg="#15803d",
            )
        else:
            result_label.config(text="Student not found.", fg="#dc2626")
    except sqlite3.Error as err:
        messagebox.showerror("Database Error", str(err))


root = tk.Tk()
root.title("Search Student")
root.geometry("600x350")

tk.Label(
    root,
    text="Search Student Record",
    font=("Arial", 18, "bold"),
    fg="#ea580c",
).pack(pady=15)

nav_frame = tk.Frame(root)
nav_frame.pack(pady=5)

tk.Button(nav_frame, text="Back Home", font=("Arial", 11), command=go_home).pack(side=tk.LEFT, padx=8)
tk.Button(nav_frame, text="Exit", font=("Arial", 11), fg="#dc2626", command=root.destroy).pack(side=tk.LEFT, padx=8)

form_frame = tk.Frame(root)
form_frame.pack(pady=20)

tk.Label(form_frame, text="Student ID:", font=("Arial", 12)).grid(row=0, column=0, padx=6, pady=6)
entry_id = tk.Entry(form_frame, font=("Arial", 12), width=20)
entry_id.grid(row=0, column=1, padx=6, pady=6)

tk.Button(
    form_frame,
    text="Search",
    font=("Arial", 12, "bold"),
    bg="#2563eb",
    fg="#ffffff",
    command=search_std,
).grid(row=0, column=2, padx=6, pady=6)

result_label = tk.Label(root, text="", font=("Arial", 12, "bold"))
result_label.pack(pady=15)

# Run once on startup so ace_college.db and std table exist immediately
get_connection().close()

root.mainloop()
