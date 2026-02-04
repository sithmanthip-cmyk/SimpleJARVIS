
# dashboard.py
import tkinter as tk

BUTTONS = {
    "Light ON": (100, 100, 150, 80),
    "Light OFF": (300, 100, 150, 80),
    "Ask AI": (500, 100, 150, 80),
}

def start_dashboard():
    root = tk.Tk()
    root.title("J.A.R.V.I.S. Dashboard")
    root.attributes('-fullscreen', True)
    root.configure(bg='black')

    canvas = tk.Canvas(root, bg='black', highlightthickness=0)
    canvas.pack(fill='both', expand=True)

    for label, (x, y, w, h) in BUTTONS.items():
        canvas.create_rectangle(x, y, x + w, y + h, fill="#444", outline="#00ffcc", width=3)
        canvas.create_text(x + w/2, y + h/2, text=label, fill="white", font=("Helvetica", 16))

    root.mainloop()
