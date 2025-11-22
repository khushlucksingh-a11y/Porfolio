import tkinter as tk
from tkinter import messagebox
import time
from PIL import Image, ImageTk
from typing import Any

class SpaceTimer:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Space Timer")
        self.root.geometry("400x500")
        self.root.configure(bg='black')

        self.timer_running = False
        self.work_min = 25
        self.break_min = 5
        self.remaining = 0
        self.sessions_completed = 0

        self.create_widgets()
    def create_widgets(self) -> None:
        self.title = tk.Label(self.root, text="Timer", font=("Orbitron", 20), bg='black', fg='white')
        self.title.pack(pady=20)

        self.timer_label = tk.Label(self.root, text="25:00", font=("DS-Digital", 48), bg="black", fg="lime")
        self.timer_label.pack(pady=10)

        self.session_label = tk.Label(self.root, text="Sessions Completed: 0", font=("Arial", 12), bg="black", fg="white")
        self.session_label.pack(pady=5)

        self.start_butn = tk.Button(self.root, text="Start", font=('Arial', 14), command=self.start_timer)
        self.start_butn.pack(pady=10)

        self.reset_btn = tk.Button(self.root, text="Reset", font=("Arial", 14), command=self.reset_timer)
        self.reset_btn.pack(pady=5)
        self.reset_btn.pack(pady=5)
    def start_timer(self) -> None:
        if not self.timer_running:
            self.remaining = self.work_min * 60
            self.timer_running = True
            self.count_down()
            self.count_down()
    def reset_timer(self) -> None:
        self.timer_running = False
        self.remaining = 0
        self.timer_label.config(text="25:00")
        self.session_label.config(text=f"Sessions Completed: {self.sessions_completed}")
        self.session_label.config(text=f"Sessions Completed: {self.sessions_completed}")
    def count_down(self) -> None:
        if self.remaining > 0 and self.timer_running:
            mins, secs = divmod(self.remaining, 60)
            self.timer_label.config(text=f"{mins:02d}:{secs:02d}")
            self.remaining -= 1
            self.root.after(1000, self.count_down)
        elif self.remaining == 0 and self.timer_running:
            self.timer_running = False
            self.sessions_completed += 1
            messagebox.showinfo("Pomodoro Complete!", "Time for a break!")
            self.timer_label.config(text="05:00")
            self.session_label.config(text=f"Sessions Completed: {self.sessions_completed}")
            self.session_label.config(text=f"Sessions Completed: {self.sessions_completed}")

# Run the app
root = tk.Tk()
app = SpaceTimer(root)
root.mainloop()
