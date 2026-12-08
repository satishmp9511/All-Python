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


def save_student():
    raw_id = entry_id.get().strip()
    name = entry_name.get().strip()
    course = entry_course.get().strip()

    if not raw_id.isdigit() or not name or not course:
        messagebox.showwarning("Missing / Invalid Input", "Enter numeric ID, Name, and Course.")
        return

    student_id = int(raw_id)
    try:
        with get_connection() as conn:
            conn.execute(
                "INSERT INTO std (id, name, course) VALUES (?, ?, ?)",
                (student_id, name, course),
            )
            conn.commit()

        status_label.config(text=f"Saved student ID {student_id} ({name}).", fg="#15803d")
        entry_id.delete(0, tk.END)
        entry_name.delete(0, tk.END)
        entry_course.delete(0, tk.END)
    except sqlite3.IntegrityError:
        messagebox.showerror("Duplicate ID", f"Student ID {student_id} already exists.")
    except sqlite3.Error as err:
        messagebox.showerror("Database Error", str(err))


root = tk.Tk()
root.title("Add Student")
root.geometry("600x400")

tk.Label(
    root,
    text="Add New Student",
    font=("Arial", 18, "bold"),
    fg="#16a34a",
).pack(pady=15)

nav_frame = tk.Frame(root)
nav_frame.pack(pady=5)

tk.Button(nav_frame, text="Back Home", font=("Arial", 11), command=go_home).pack(side=tk.LEFT, padx=8)
tk.Button(nav_frame, text="Exit", font=("Arial", 11), fg="#dc2626", command=root.destroy).pack(side=tk.LEFT, padx=8)

form_frame = tk.Frame(root)
form_frame.pack(pady=20)

tk.Label(form_frame, text="Student ID:", font=("Arial", 12)).grid(row=0, column=0, padx=8, pady=8, sticky="e")
entry_id = tk.Entry(form_frame, font=("Arial", 12), width=25)
entry_id.grid(row=0, column=1, padx=8, pady=8)

tk.Label(form_frame, text="Full Name:", font=("Arial", 12)).grid(row=1, column=0, padx=8, pady=8, sticky="e")
entry_name = tk.Entry(form_frame, font=("Arial", 12), width=25)
entry_name.grid(row=1, column=1, padx=8, pady=8)

tk.Label(form_frame, text="Course:", font=("Arial", 12)).grid(row=2, column=0, padx=8, pady=8, sticky="e")
entry_course = tk.Entry(form_frame, font=("Arial", 12), width=25)
entry_course.grid(row=2, column=1, padx=8, pady=8)

tk.Button(
    root,
    text="Save Student",
    font=("Arial", 12, "bold"),
    bg="#16a34a",
    fg="#ffffff",
    width=16,
    command=save_student,
).pack(pady=10)

status_label = tk.Label(root, text="", font=("Arial", 12, "bold"))
status_label.pack(pady=8)

get_connection().close()

root.mainloop()
