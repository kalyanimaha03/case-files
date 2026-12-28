
import tkinter as tk

from style import *
from game_data import CASES


def create_scrollable_area(parent):
    wrapper = tk.Frame(parent, bg=BG)
    wrapper.pack(fill="both", expand=True, padx=30, pady=12)

    canvas = tk.Canvas(
        wrapper,
        bg=BG,
        highlightthickness=0,
        borderwidth=0
    )

    # Clearly visible scrollbar
    scrollbar = tk.Scrollbar(
        wrapper,
        orient="vertical",
        command=canvas.yview,
        width=18,
        bg=CARD_LIGHT,
        troughcolor="#171415",
        activebackground=GOLD,
        relief="flat",
        borderwidth=0,
        highlightthickness=0
    )

    canvas.configure(yscrollcommand=scrollbar.set)

    scrollbar.pack(side="right", fill="y")
    canvas.pack(side="left", fill="both", expand=True)

    content = tk.Frame(canvas, bg=BG)

    window_id = canvas.create_window(
        (0, 0),
        window=content,
        anchor="nw"
    )

    def update_scroll(event=None):
        canvas.configure(scrollregion=canvas.bbox("all"))

    def update_width(event):
        canvas.itemconfigure(window_id, width=event.width)

    content.bind("<Configure>", update_scroll)
    canvas.bind("<Configure>", update_width)

    def mousewheel(event):
        canvas.yview_scroll(
            int(-1 * (event.delta / 120)),
            "units"
        )

    canvas.bind("<Enter>", lambda event: canvas.bind_all(
        "<MouseWheel>", mousewheel
    ))

    canvas.bind("<Leave>", lambda event: canvas.unbind_all(
        "<MouseWheel>"
    ))

    return content


def show_cases(app):
    app.clear_page()

    app.add_header(
        "CASE ARCHIVES",
        "Choose your next investigation."
    )

    container = create_scrollable_area(app.content)

    make_button(
        container,
        "← BACK TO DASHBOARD",
        app.show_home,
        CARD_LIGHT
    ).pack(anchor="w", pady=(0, 12))

    for case in CASES:

        progress = app.progress.get(case["id"], {})
        completed = progress.get("completed", False)

        card = tk.Frame(
            container,
            bg=CARD,
            highlightbackground=BORDER,
            highlightthickness=1
        )
        card.pack(fill="x", pady=6)

        details = tk.Frame(card, bg=CARD)
        details.pack(
            side="left",
            fill="both",
            expand=True,
            padx=15,
            pady=10
        )

        tk.Label(
            details,
            text=f'CASE #{case["id"]} | {case["category"]}',
            bg=CARD,
            fg=GOLD,
            font=(FONT, 9, "bold")
        ).pack(anchor="w")

        tk.Label(
            details,
            text=case["title"],
            bg=CARD,
            fg=TEXT,
            font=(TITLE_FONT, 15, "bold")
        ).pack(anchor="w", pady=3)

        tk.Label(
            details,
            text=case["description"],
            bg=CARD,
            fg=MUTED,
            font=(FONT, 9),
            wraplength=650,
            justify="left"
        ).pack(anchor="w")

        tk.Label(
            details,
            text=f'Difficulty: {case["difficulty"]} | '
                 f'Suspects: {len(case["suspects"])} | '
                 f'Evidence: {len(case["clues"])}',
            bg=CARD,
            fg=GOLD,
            font=(FONT, 9)
        ).pack(anchor="w", pady=5)

        make_button(
            card,
            "SOLVED ✓" if completed else "INVESTIGATE →",
            lambda cid=case["id"]: show_case_details(app, cid),
            GREEN if completed else RED
        ).pack(side="right", padx=15, pady=12)


def show_case_details(app, case_id):
    from investigation import show_investigation

    app.clear_page()

    case = next(
        (c for c in CASES if c["id"] == case_id),
        None
    )

    if case is None:
        return

    app.add_header(
        "CASE BRIEFING",
        "Read the incident report carefully."
    )

    container = create_scrollable_area(app.content)

    tk.Label(
        container,
        text="CASE #" + str(case["id"]),
        bg=BG,
        fg=GOLD,
        font=(FONT, 11, "bold")
    ).pack(anchor="w", pady=(10, 5))

    tk.Label(
        container,
        text=case["title"],
        bg=BG,
        fg=TEXT,
        font=(TITLE_FONT, 26, "bold")
    ).pack(anchor="w", pady=5)

    information = [
        ("CATEGORY", case["category"]),
        ("INCIDENT", case["description"]),
        ("VICTIM / TARGET", case["victim"]),
        ("LOCATION", case["location"]),
        (
            "SUSPECTS",
            ", ".join(s["name"] for s in case["suspects"])
        ),
        (
            "YOUR MISSION",
            "Examine all four clues, interrogate suspects, "
            "save your notes and identify the culprit."
        )
    ]

    for heading, value in information:

        tk.Label(
            container,
            text=heading,
            bg=BG,
            fg=GOLD,
            font=(FONT, 9, "bold")
        ).pack(anchor="w", pady=(12, 2))

        tk.Label(
            container,
            text=value,
            bg=BG,
            fg=TEXT,
            font=(FONT, 10),
            wraplength=750,
            justify="left"
        ).pack(anchor="w")

    buttons = tk.Frame(container, bg=BG)
    buttons.pack(anchor="w", pady=20)

    make_button(
        buttons,
        "START INVESTIGATION →",
        lambda: show_investigation(app, case_id)
    ).pack(side="left", padx=(0, 10))

    make_button(
        buttons,
        "← BACK TO ARCHIVES",
        app.show_cases,
        CARD_LIGHT
    ).pack(side="left")
