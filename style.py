
import tkinter as tk

# ================= COLORS =================

BG = "#111318"
SIDEBAR = "#191D25"
CARD = "#202530"
CARD_LIGHT = "#2B3340"
BORDER = "#394252"

RED = "#B83B4B"
RED_HOVER = "#D34D60"
GOLD = "#D5A85C"

TEXT = "#F3F3F5"
MUTED = "#A5ADBA"
GREEN = "#55B987"
WHITE = "#FFFFFF"

FONT = "Segoe UI"
TITLE_FONT = "Georgia"


# ================= BUTTON FUNCTION =================

def make_button(parent, text, command, color=RED):

    button = tk.Button(
        parent,
        text=text,
        command=command,
        bg=color,
        fg=WHITE,
        activebackground=RED_HOVER,
        activeforeground=WHITE,
        relief="flat",
        bd=0,
        cursor="hand2",
        font=(FONT, 10, "bold"),
        padx=15,
        pady=10
    )

    return button


# Compatibility with older code

def style_button(button, color=RED):

    button.configure(
        bg=color,
        fg=WHITE,
        activebackground=RED_HOVER,
        activeforeground=WHITE,
        relief="flat",
        bd=0,
        cursor="hand2",
        font=(FONT, 10, "bold"),
        padx=15,
        pady=10
    )

    return button
