
import tkinter as tk
from tkinter import messagebox

# TEAM 7 RED NEON UI

BG = "#080808"
RED = "#ff003c"
NEON = "#ff1744"
WHITE = "#ffffff"
DARK = "#160006"

root = tk.Tk()
root.title("TEAM 7 | RED NEON")
root.geometry("800x500")
root.configure(bg=BG)
root.resizable(False, False)

# Main frame
main = tk.Frame(root, bg=BG)
main.pack(fill="both", expand=True, padx=25, pady=25)

# Title
title = tk.Label(
    main,
    text="TEAM 7",
    font=("Arial", 36, "bold"),
    fg=NEON,
    bg=BG
)
title.pack(pady=(15, 0))

subtitle = tk.Label(
    main,
    text="RED NEON GAMING PANEL",
    font=("Arial", 12, "bold"),
    fg=WHITE,
    bg=BG
)
subtitle.pack(pady=5)

# Neon line
line = tk.Frame(main, bg=RED, height=3)
line.pack(fill="x", pady=20)

# Status
status = tk.Label(
    main,
    text="● SYSTEM READY",
    font=("Consolas", 13, "bold"),
    fg=NEON,
    bg=BG
)
status.pack(pady=15)


def button_action():
    status.config(
        text="● TEAM 7 READY",
        fg=NEON
    )


def create_button(text, command):
    return tk.Button(
        main,
        text=text,
        command=command,
        font=("Arial", 13, "bold"),
        fg=WHITE,
        bg=DARK,
        activeforeground=WHITE,
        activebackground=RED,
        relief="flat",
        bd=0,
        highlightbackground=RED,
        highlightcolor=NEON,
        highlightthickness=2,
        cursor="hand2",
        width=25,
        height=2
    )


# Buttons
btn1 = create_button("TEAM 7", button_action)
btn1.pack(pady=10)

btn2 = create_button("RED NEON MODE", button_action)
btn2.pack(pady=10)

btn3 = create_button("EXIT", root.destroy)
btn3.pack(pady=10)

# Footer
footer = tk.Label(
    main,
    text="TEAM 7  |  GAMING COMMUNITY",
    font=("Consolas", 10),
    fg=RED,
    bg=BG
)
footer.pack(side="bottom", pady=10)

root.mainloop()
