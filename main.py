
import tkinter as tk
from tkinter import messagebox

from style import *
from game_data import CASES, load_progress, save_progress, default_progress


class CaseFilesApp:

    def __init__(self, root):
        self.root = root

        self.root.title("CASE FILES | Detective Investigation")
        self.root.geometry("1150x760")
        self.root.minsize(900, 650)
        self.root.configure(bg=BG)

        self.progress = load_progress()

        for case in CASES:
            if case["id"] not in self.progress:
                self.progress[case["id"]] = default_progress()

        self.content = None

        self.root.protocol("WM_DELETE_WINDOW", self.exit_game)

        self.show_home()

    def clear_page(self):
        if self.content is not None:
            self.content.destroy()

        self.content = tk.Frame(self.root, bg=BG)
        self.content.pack(fill="both", expand=True)

    def add_header(self, heading, subtitle):
        header = tk.Frame(self.content, bg=SIDEBAR)
        header.pack(fill="x")

        tk.Label(
            header,
            text="◆ CASE FILES",
            bg=SIDEBAR,
            fg=RED_HOVER,
            font=(FONT, 13, "bold")
        ).pack(anchor="w", padx=25, pady=(12, 3))

        tk.Label(
            header,
            text=heading,
            bg=SIDEBAR,
            fg=TEXT,
            font=(TITLE_FONT, 22, "bold")
        ).pack(anchor="w", padx=25)

        tk.Label(
            header,
            text=subtitle,
            bg=SIDEBAR,
            fg=MUTED,
            font=(FONT, 9)
        ).pack(anchor="w", padx=25, pady=(2, 12))

    def show_home(self):
        self.clear_page()

        self.add_header(
            "THE DETECTIVE BUREAU",
            "Every mystery has a truth. Find it."
        )

        completed = sum(
            1 for p in self.progress.values()
            if p["completed"]
        )

        score = sum(
            p["score"] for p in self.progress.values()
        )

        remaining = len(CASES) - completed

        if completed == 5:
            rank = "MASTER DETECTIVE"
        elif completed >= 3:
            rank = "SENIOR DETECTIVE"
        elif completed >= 1:
            rank = "JUNIOR DETECTIVE"
        else:
            rank = "ROOKIE DETECTIVE"

        welcome = tk.Frame(self.content, bg=BG)
        welcome.pack(fill="both", expand=True, padx=35, pady=15)

        tk.Label(
            welcome,
            text="WELCOME, DETECTIVE.",
            bg=BG,
            fg=GOLD,
            font=(FONT, 11, "bold")
        ).pack(anchor="w", pady=3)

        tk.Label(
            welcome,
            text="The truth is hidden\nin the evidence.",
            bg=BG,
            fg=TEXT,
            font=(TITLE_FONT, 30, "bold"),
            justify="left"
        ).pack(anchor="w", pady=5)

        tk.Label(
            welcome,
            text="Investigate mysterious incidents, question suspects,\n"
                 "collect evidence and uncover the truth.",
            bg=BG,
            fg=MUTED,
            font=(FONT, 10),
            justify="left"
        ).pack(anchor="w", pady=5)

        # Navigation buttons

        buttons = tk.Frame(welcome, bg=BG)
        buttons.pack(anchor="w", pady=12)

        make_button(
            buttons,
            "OPEN CASE ARCHIVES  →",
            self.show_cases
        ).pack(side="left", padx=(0, 12))

        make_button(
            buttons,
            "EXIT GAME",
            self.exit_game,
            CARD_LIGHT
        ).pack(side="left")

        # Statistics

        stats = tk.Frame(welcome, bg=BG)
        stats.pack(fill="x", pady=12)

        values = [
            ("TOTAL CASES", len(CASES)),
            ("SOLVED CASES", completed),
            ("PENDING CASES", remaining),
            ("TOTAL POINTS", score)
        ]

        for heading, value in values:
            card = tk.Frame(
                stats,
                bg=CARD,
                highlightbackground=BORDER,
                highlightthickness=1
            )

            card.pack(
                side="left",
                fill="both",
                expand=True,
                padx=4,
                ipady=8
            )

            tk.Label(
                card,
                text=str(value),
                bg=CARD,
                fg=GOLD,
                font=(TITLE_FONT, 23, "bold")
            ).pack(pady=(6, 2))

            tk.Label(
                card,
                text=heading,
                bg=CARD,
                fg=MUTED,
                font=(FONT, 8, "bold")
            ).pack(pady=(0, 6))

        # Detective rank

        rank_card = tk.Frame(
            welcome,
            bg=CARD,
            highlightbackground=BORDER,
            highlightthickness=1
        )
        rank_card.pack(fill="x", pady=10)

        tk.Label(
            rank_card,
            text="YOUR DETECTIVE RANK",
            bg=CARD,
            fg=GOLD,
            font=(FONT, 9, "bold")
        ).pack(anchor="w", padx=15, pady=(9, 2))

        tk.Label(
            rank_card,
            text=rank,
            bg=CARD,
            fg=TEXT,
            font=(TITLE_FONT, 17, "bold")
        ).pack(anchor="w", padx=15, pady=(0, 9))

        tk.Label(
            self.content,
            text="CASE FILES © DETECTIVE BUREAU",
            bg=BG,
            fg=MUTED,
            font=(FONT, 8)
        ).pack(pady=5)

    def show_cases(self):
        from cases import show_cases
        show_cases(self)

    def exit_game(self):
        try:
            save_progress(self.progress)

        except OSError as error:
            messagebox.showerror(
                "Save Error",
                f"Could not save progress:\n{error}"
            )
            return

        self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = CaseFilesApp(root)
    root.mainloop()
