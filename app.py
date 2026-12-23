import tkinter as tk
from tkinter import ttk
from weather import days, min_max, average, most_common

root = tk.Tk()
root.title("Ауа райын талдау")
root.configure(bg="#eef4fb")

tk.Label(root, text="Ауа райын талдау", font=("Segoe UI", 18, "bold"),
         bg="#1f4e79", fg="white", pady=10).pack(fill="x")

table = ttk.Treeview(root, columns=("date", "temp", "state"), show="headings", height=7)
for column, title in (("date", "Күні"), ("temp", "Температура"), ("state", "Ауа райы")):
    table.heading(column, text=title)
    table.column(column, width=180, anchor="center")
table.pack(padx=15, pady=10)

stats = tk.Label(root, font=("Segoe UI", 12), bg="#eef4fb", justify="left")
stats.pack(pady=5)

updates = []

def refresh():
    table.delete(*table.get_children())
    for day in days:
        table.insert("", "end", values=day)
    table.yview_moveto(1)
    low, high = min_max(days)
    stats.config(text=f"Ең төмен: {low}°C    Ең жоғары: {high}°C\n"
                      f"Орташа: {average(days)}°C    Жиі кездесетін: {most_common(days)}")
    for update in updates:
        update()

refresh()
import chart
updates.append(chart.create(root, days))
import form
form.create(root, days, refresh)
# EXTRA
root.mainloop()
