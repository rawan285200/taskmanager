import tkinter as tk
from tkinter import messagebox
import os

#---------------- Colors & Styles ----------------#
BG_COLOR = "#fff0f6"       # pinky background
CARD_COLOR = "#ffffff"     # white card
BTN_COLOR = "#ff80ab"      # cute pink button
BTN_HOVER = "#ff4081"      # darker pink hover
TEXT_COLOR = "#444"        # gray text

TASKS_FILE = "tasks.txt"
tasks_vars = []  # list to keep track of task variables

#---------------- Functions ----------------#
def add_task():
    task = entry.get().strip()
    if task:
        var = tk.BooleanVar(value=False)
        chk = tk.Checkbutton(tasks_frame, text=f"♡ {task}", variable=var,
                             bg="#f8bbd0", fg=TEXT_COLOR, anchor="w",
                             font=("Comic Sans MS", 12), relief="flat",
                             selectcolor=BG_COLOR)
        chk.pack(fill="x", pady=2, padx=10, anchor="w")
        tasks_vars.append((var, task, chk))
        entry.delete(0, tk.END)
        save_tasks()
    else:
        messagebox.showwarning("Oops!", "اكتبي التاسك الأول ✨")

def delete_task():
    for var, task, chk in tasks_vars[:]:
        if var.get():  # if checked
            chk.destroy()
            tasks_vars.remove((var, task, chk))
    save_tasks()

def save_tasks():
    with open(TASKS_FILE, "w", encoding="utf-8") as f:
        for var, task, chk in tasks_vars:
            f.write(f"{var.get()}|{task}\n")

def load_tasks():
    if os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, "r", encoding="utf-8") as f:
            for line in f:
                done, task = line.strip().split("|", 1)
                var = tk.BooleanVar(value=(done == "True"))
                chk = tk.Checkbutton(tasks_frame, text=task, variable=var,
                                     bg="#f8bbd0", fg=TEXT_COLOR, anchor="w",
                                     font=("Comic Sans MS", 12), relief="flat",
                                     selectcolor=BG_COLOR)
                chk.pack(fill="x", pady=2, padx=10, anchor="w")
                tasks_vars.append((var, task, chk))

#---------------- Main Window ----------------#
root = tk.Tk()
root.title("✨ To-Do List ✨")
root.geometry("400x500")
root.config(bg=BG_COLOR)

#---------------- Card Frame ----------------#
card = tk.Frame(root, bg=CARD_COLOR, bd=0, relief="flat")
card.place(relx=0.5, rely=0.5, anchor="center", width=340, height=420)

title = tk.Label(card, text="My Tasks 💖", bg=CARD_COLOR,
                 fg=BTN_COLOR, font=("Comic Sans MS", 20, "bold"))
title.pack(pady=15)

#---------------- Entry ----------------#
entry = tk.Entry(card, font=("Comic Sans MS", 12),
                 bg="#fce4ec", fg=TEXT_COLOR, bd=0, relief="flat", justify="center")
entry.pack(pady=10, ipady=6, fill="x", padx=30)

#---------------- Buttons ----------------#
def on_enter(e): e.widget['bg'] = BTN_HOVER
def on_leave(e): e.widget['bg'] = BTN_COLOR

btn_add = tk.Button(card, text="Add Task", bg=BTN_COLOR, fg="white",
                    font=("Comic Sans MS", 12, "bold"), relief="flat", command=add_task)
btn_add.pack(pady=5, ipadx=10, ipady=5)

btn_del = tk.Button(card, text="Delete Task (Checked)", bg=BTN_COLOR, fg="white",
                    font=("Comic Sans MS", 12, "bold"), relief="flat", command=delete_task)
btn_del.pack(pady=5, ipadx=10, ipady=5)

for btn in (btn_add, btn_del):
    btn.bind("<Enter>", on_enter)
    btn.bind("<Leave>", on_leave)

#---------------- Tasks Frame ----------------#
tasks_frame = tk.Frame(card, bg="#f8bbd0")
tasks_frame.pack(pady=15, padx=20, fill="both", expand=True)

# تحميل المهام المحفوظة
load_tasks()

root.mainloop()