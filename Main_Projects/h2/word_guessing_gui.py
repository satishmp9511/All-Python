import random
import tkinter as tk
from tkinter import messagebox

word_bank = [
    'rhythm', 'quiz', 'sphinx', 'galaxy', 'crypt', 'subway', 'oxygen', 'zombie', 'vortex', 'blizzard',
    'india', 'japan', 'tokyo', 'singapore', 'brazil', 'australia', 'egypt', 'france', 'london', 'canada',
    'pubg', 'minecraft', 'fortnite', 'valorant', 'headshot', 'streamer', 'gameplay', 'respawn', 'joystick',
    'console', 'jupiter', 'asteroid', 'blackhole', 'astronaut', 'telescope', 'supernova', 'satellite',
    'universe', 'meteor', 'cricket', 'stumped', 'boundary', 'stadium', 'football', 'marathon', 'champion',
    'penalty', 'badminton', 'rizz', 'ohio', 'sigma', 'tiktok', 'skibidi', 'gyatt', 'mewing', 'bhanjan',
    'cap', 'sus', 'fanum', 'python', 'algorithm', 'developer', 'database', 'variable', 'function', 'compiler',
    'bug', 'keyboard', 'internet', 'batman', 'ironman', 'spiderman', 'thor', 'avengers', 'gotham', 'joker',
    'deadpool', 'wolverine', 'matrix', 'cheetah', 'elephant', 'kangaroo', 'dolphin', 'panther', 'chameleon',
    'gorilla', 'octopus', 'penguin', 'crocodile', 'samosa', 'biryani', 'panipuri', 'dosa', 'jalebi', 'momos',
    'shawarma', 'pavbhaji', 'gulabjamun', 'lassi'
]

class HangmanGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Word Guessing Game (Hangman)")
        self.root.geometry("600x500")
        self.root.config(bg="#2C3E50")

        self.reset_game()

        self.title_label = tk.Label(
            root, text="WORD GUESSING GAME", font=("Arial", 22, "bold"),
            bg="#2C3E50", fg="#ECF0F1"
        )
        self.title_label.pack(pady=15)

        self.attempts_label = tk.Label(
            root, text=f"Attempts Left: {self.attempts}", font=("Arial", 14),
            bg="#2C3E50", fg="#E74C3C"
        )
        self.attempts_label.pack(pady=5)

        self.word_label = tk.Label(
            root, text=" ".join(self.guessed_word), font=("Consolas", 28, "bold"),
            bg="#2C3E50", fg="#F1C40F"
        )
        self.word_label.pack(pady=20)

        self.keyboard_frame = tk.Frame(root, bg="#2C3E50")
        self.keyboard_frame.pack(pady=10)

        self.buttons = {}
        self.create_keyboard()

        self.restart_btn = tk.Button(
            root, text="Reset / New Word", font=("Arial", 12, "bold"),
            bg="#27AE60", fg="white", activebackground="#2ECC71",
            command=self.restart_game
        )
        self.restart_btn.pack(pady=15)

    def reset_game(self):
        self.word = random.choice(word_bank).lower()
        self.attempts = len(self.word)
        self.guessed_word = ['_'] * len(self.word)

    def create_keyboard(self):
        letters = "abcdefghijklmnopqrstuvwxyz"
        row, col = 0, 0

        for letter in letters:
            btn = tk.Button(
                self.keyboard_frame, text=letter.upper(), width=4, height=2,
                font=("Arial", 10, "bold"), bg="#34495E", fg="white",
                activebackground="#7F8C8D",
                command=lambda l=letter: self.make_guess(l)
            )
            btn.grid(row=row, column=col, padx=3, pady=3)
            self.buttons[letter] = btn

            col += 1
            if col > 8:
                col = 0
                row += 1

    def make_guess(self, letter):
        self.buttons[letter].config(state="disabled", bg="#7F8C8D")

        if letter in self.word:
            for i in range(len(self.word)):
                if self.word[i] == letter:
                    self.guessed_word[i] = letter
            self.word_label.config(text=" ".join(self.guessed_word))

            if '_' not in self.guessed_word:
                messagebox.showinfo("Congratulations!", f" You guessed the word: {self.word.upper()}")
                self.disable_all_buttons()
        else:
            self.attempts -= 1
            self.attempts_label.config(text=f"Attempts Left: {self.attempts}")

            if self.attempts == 0:
                messagebox.showerror("Game Over", f" You ran out of attempts!\nThe word was: {self.word.upper()}")
                self.disable_all_buttons()

    def disable_all_buttons(self):
        for btn in self.buttons.values():
            btn.config(state="disabled")

    def restart_game(self):
        self.reset_game()
        self.attempts_label.config(text=f"Attempts Left: {self.attempts}")
        self.word_label.config(text=" ".join(self.guessed_word))

        for letter, btn in self.buttons.items():
            btn.config(state="normal", bg="#34495E")

if __name__ == "__main__":
    root = tk.Tk()
    app = HangmanGame(root)
    root.mainloop()
