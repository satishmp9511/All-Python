import os
import sys
import tkinter as tk

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def open_script(filename):
    script_path = os.path.join(BASE_DIR, filename)
    root.destroy()
    os.system(f'"{sys.executable}" "{script_path}"')


root = tk.Tk()
root.title("ACE College - Home")
root.geometry("500x300")
root.configure(bg="#1e293b")

tk.Label(
    root,
    text="Welcome To ACE College",
    font=("Arial", 20, "bold"),
    fg="#f97316",
    bg="#1e293b",
).pack(pady=25)

btn_frame = tk.Frame(root, bg="#1e293b")
btn_frame.pack(pady=15)

tk.Button(
    btn_frame,
    text="Search Student",
    font=("Arial", 12, "bold"),
    fg="#ffffff",
    bg="#2563eb",
    width=15,
    command=lambda: open_script("search_student.py"),
).grid(row=0, column=0, padx=10, pady=10)

tk.Button(
    btn_frame,
    text="Add Student",
    font=("Arial", 12, "bold"),
    fg="#ffffff",
    bg="#16a34a",
    width=15,
    command=lambda: open_script("add_student.py"),
).grid(row=0, column=1, padx=10, pady=10)

tk.Button(
    root,
    text="Exit",
    font=("Arial", 12, "bold"),
    fg="#ffffff",
    bg="#dc2626",
    width=12,
    command=root.destroy,
).pack(pady=15)

root.mainloop()
