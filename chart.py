import tkinter as tk

def create(root, days):
    canvas = tk.Canvas(root, width=560, height=180, bg="white", highlightthickness=0)
    canvas.pack(padx=15, pady=5)

    def draw():
        canvas.delete("all")
        shown = days[-7:]
        canvas.create_line(20, 90, 540, 90, fill="gray")
        for i, (date, temp, state) in enumerate(shown):
            x = 40 + i * 75
            y = 90 - temp
            color = "#2e75b6" if temp <= 0 else "#c55a11"
            canvas.create_rectangle(x, 90, x + 35, y, fill=color, outline="")
            canvas.create_text(x + 17, y + 10 if temp <= 0 else y - 10, text=f"{temp}°")
            canvas.create_text(x + 17, 170, text=date)

    draw()
    return draw
