import tkinter as tk
from tkinter import messagebox
from weather import make_day

def create(root, days, refresh):
    frame = tk.Frame(root, bg="#eef4fb")
    frame.pack(pady=10)
    entries = []
    for i, title in enumerate(("Күні", "Температура", "Ауа райы")):
        tk.Label(frame, text=title, bg="#eef4fb").grid(row=0, column=i)
        entry = tk.Entry(frame, width=16, justify="center")
        entry.grid(row=1, column=i, padx=5)
        entries.append(entry)

    def add():
        try:
            day = make_day(*(e.get() for e in entries))
        except ValueError as error:
            messagebox.showerror("Қате", str(error))
            return
        days.append(day)
        for entry in entries:
            entry.delete(0, "end")
        refresh()

    tk.Button(frame, text="Қосу", command=add, bg="#1f4e79", fg="white",
              width=12).grid(row=1, column=3, padx=5)
