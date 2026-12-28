
import tkinter as tk
from tkinter import messagebox

from style import *
from game_data import (
    get_case,
    default_progress,
    save_progress
)


def show_investigation(app, case_id):

    app.clear_page()

    case = get_case(case_id)

    if case is None:
        messagebox.showerror("Error", "Case not found.")
        app.show_cases()
        return

    if case_id not in app.progress:
        app.progress[case_id] = default_progress()

    progress = app.progress[case_id]

    app.add_header(
        "ACTIVE INVESTIGATION",
        case["title"] + " | Case #" + case_id
    )

    # Scrollable page

    outer = tk.Frame(app.content, bg=BG)
    outer.pack(fill="both", expand=True)

    canvas = tk.Canvas(
        outer,
        bg=BG,
        highlightthickness=0
    )

    scrollbar = tk.Scrollbar(
        outer,
        orient="vertical",
        command=canvas.yview
    )

    scroll_frame = tk.Frame(canvas, bg=BG)

    window_id = canvas.create_window(
        (0, 0),
        window=scroll_frame,
        anchor="nw"
    )

    def update_scroll(event=None):
        canvas.configure(scrollregion=canvas.bbox("all"))

    def update_width(event):
        canvas.itemconfigure(
            window_id,
            width=event.width
        )

    scroll_frame.bind("<Configure>", update_scroll)
    canvas.bind("<Configure>", update_width)

    canvas.configure(yscrollcommand=scrollbar.set)

    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    # Case summary

    summary = tk.Frame(scroll_frame, bg=CARD)
    summary.pack(fill="x", padx=20, pady=12)

    tk.Label(
        summary,
        text="INVESTIGATION REPORT",
        bg=CARD,
        fg=GOLD,
        font=(FONT, 11, "bold")
    ).pack(anchor="w", padx=15, pady=(12, 4))

    tk.Label(
        summary,
        text=case["description"],
        bg=CARD,
        fg=TEXT,
        font=(FONT, 10),
        wraplength=850,
        justify="left"
    ).pack(anchor="w", padx=15, pady=(0, 12))

    # Suspects

    tk.Label(
        scroll_frame,
        text="01  SUSPECT PROFILES",
        bg=BG,
        fg=GOLD,
        font=(FONT, 13, "bold")
    ).pack(anchor="w", padx=22, pady=8)

    for suspect in case["suspects"]:

        card = tk.Frame(scroll_frame, bg=CARD)
        card.pack(fill="x", padx=20, pady=5)

        tk.Label(
            card,
            text=suspect["name"],
            bg=CARD,
            fg=TEXT,
            font=(FONT, 12, "bold")
        ).pack(anchor="w", padx=15, pady=(10, 3))

        tk.Label(
            card,
            text=suspect["role"],
            bg=CARD,
            fg=GOLD,
            font=(FONT, 9)
        ).pack(anchor="w", padx=15)

        tk.Label(
            card,
            text='"' + suspect["statement"] + '"',
            bg=CARD,
            fg=MUTED,
            font=(FONT, 10),
            wraplength=850,
            justify="left"
        ).pack(anchor="w", padx=15, pady=6)

        make_button(
            card,
            "INTERROGATE",
            lambda s=suspect: interrogate(app, s),
            CARD_LIGHT
        ).pack(anchor="w", padx=15, pady=(0, 10))

    # Evidence

    tk.Label(
        scroll_frame,
        text="02  EVIDENCE ROOM",
        bg=BG,
        fg=GOLD,
        font=(FONT, 13, "bold")
    ).pack(anchor="w", padx=22, pady=8)

    for index, clue in enumerate(case["clues"]):

        name, description = clue
        clue_id = str(index)

        discovered = clue_id in progress["discovered"]

        card = tk.Frame(scroll_frame, bg=CARD)
        card.pack(fill="x", padx=20, pady=5)

        tk.Label(
            card,
            text=f"EVIDENCE {index + 1}: {name}",
            bg=CARD,
            fg=TEXT,
            font=(FONT, 11, "bold")
        ).pack(anchor="w", padx=15, pady=(10, 5))

        if discovered:
            tk.Label(
                card,
                text=description,
                bg=CARD,
                fg=MUTED,
                font=(FONT, 10),
                wraplength=850,
                justify="left"
            ).pack(anchor="w", padx=15, pady=5)

        def examine(i=index):

            current = app.progress[case_id]

            if str(i) not in current["discovered"]:
                current["discovered"].append(str(i))

            try:
                save_progress(app.progress)
            except OSError as error:
                messagebox.showerror(
                    "Save Error",
                    str(error)
                )
                return

            show_investigation(app, case_id)

        make_button(
            card,
            "DISCOVERED ✓" if discovered else "EXAMINE EVIDENCE",
            examine,
            GREEN if discovered else RED
        ).pack(anchor="w", padx=15, pady=(5, 10))

    # Notebook

    tk.Label(
        scroll_frame,
        text="03  DETECTIVE'S NOTEBOOK",
        bg=BG,
        fg=GOLD,
        font=(FONT, 13, "bold")
    ).pack(anchor="w", padx=22, pady=8)

    notebook = tk.Frame(scroll_frame, bg=CARD)
    notebook.pack(fill="x", padx=20, pady=5)

    notes = tk.Text(
        notebook,
        height=5,
        bg=CARD_LIGHT,
        fg=TEXT,
        insertbackground=WHITE,
        font=(FONT, 10),
        relief="flat",
        wrap="word"
    )

    notes.pack(fill="x", padx=12, pady=12)
    notes.insert("1.0", progress["notes"])

    def save_notes():

        progress["notes"] = notes.get("1.0", "end-1c")

        try:
            save_progress(app.progress)
            messagebox.showinfo(
                "Saved",
                "Your investigation notes have been saved!"
            )
        except OSError as error:
            messagebox.showerror("Save Error", str(error))

    # Action buttons

    actions = tk.Frame(scroll_frame, bg=BG)
    actions.pack(fill="x", padx=20, pady=15)

    make_button(
        actions,
        "SAVE NOTES",
        save_notes,
        CARD_LIGHT
    ).pack(side="left", padx=(0, 10))

    make_button(
        actions,
        "SUBMIT FINAL VERDICT →",
        lambda: solve_case(app, case_id, notes)
    ).pack(side="left")

    make_button(
        actions,
        "BACK TO CASES",
        app.show_cases,
        CARD_LIGHT
    ).pack(side="right")


def interrogate(app, suspect):

    window = tk.Toplevel(app.root)
    window.title("Suspect Interrogation")
    window.geometry("460x360")
    window.configure(bg=BG)
    window.resizable(False, False)
    window.transient(app.root)
    window.grab_set()

    tk.Label(
        window,
        text="INTERROGATION ROOM",
        bg=BG,
        fg=GOLD,
        font=(FONT, 14, "bold")
    ).pack(pady=20)

    tk.Label(
        window,
        text=suspect["name"],
        bg=BG,
        fg=TEXT,
        font=(TITLE_FONT, 22, "bold")
    ).pack()

    tk.Label(
        window,
        text=suspect["role"],
        bg=BG,
        fg=MUTED,
        font=(FONT, 10)
    ).pack(pady=5)

    tk.Label(
        window,
        text="DETECTIVE: Can you explain your involvement?",
        bg=CARD,
        fg=TEXT,
        font=(FONT, 10),
        wraplength=390,
        pady=12
    ).pack(fill="x", padx=20, pady=15)

    tk.Label(
        window,
        text="SUSPECT'S RESPONSE",
        bg=BG,
        fg=GOLD,
        font=(FONT, 10, "bold")
    ).pack(anchor="w", padx=25)

    tk.Label(
        window,
        text=suspect["secret"],
        bg=CARD,
        fg=TEXT,
        font=(FONT, 11),
        wraplength=370,
        justify="left",
        padx=15,
        pady=18
    ).pack(fill="x", padx=20, pady=8)

    make_button(
        window,
        "CLOSE",
        window.destroy
    ).pack(pady=12)


def solve_case(app, case_id, notes):

    case = get_case(case_id)
    progress = app.progress[case_id]

    if progress["completed"]:
        messagebox.showinfo(
            "Completed",
            "You have already solved this case!"
        )
        return

    if len(progress["discovered"]) != len(case["clues"]):
        messagebox.showwarning(
            "Investigation Incomplete",
            "Examine all four clues before submitting your verdict."
        )
        return

    window = tk.Toplevel(app.root)
    window.title("Final Verdict")
    window.geometry("440x380")
    window.configure(bg=BG)
    window.resizable(False, False)
    window.transient(app.root)
    window.grab_set()

    tk.Label(
        window,
        text="FINAL INVESTIGATION REPORT",
        bg=BG,
        fg=GOLD,
        font=(FONT, 13, "bold")
    ).pack(pady=20)

    tk.Label(
        window,
        text="Who is responsible?",
        bg=BG,
        fg=TEXT,
        font=(TITLE_FONT, 20, "bold")
    ).pack(pady=10)

    selected = tk.StringVar(value="")

    for suspect in case["suspects"]:

        tk.Radiobutton(
            window,
            text=suspect["name"],
            variable=selected,
            value=suspect["name"],
            bg=BG,
            fg=TEXT,
            selectcolor=CARD,
            activebackground=BG,
            activeforeground=GOLD,
            font=(FONT, 11)
        ).pack(anchor="w", padx=80, pady=5)

    def submit():

        answer = selected.get()

        if not answer:
            messagebox.showwarning(
                "Missing Answer",
                "Select a suspect first."
            )
            return

        if answer != case["culprit"]:
            messagebox.showerror(
                "Incorrect Verdict",
                "That suspect is not responsible. "
                "Review your evidence and try again."
            )
            return

        progress["completed"] = True
        progress["score"] = 100
        progress["notes"] = notes.get("1.0", "end-1c")

        try:
            save_progress(app.progress)
        except OSError as error:
            progress["completed"] = False
            progress["score"] = 0

            messagebox.showerror(
                "Save Error",
                f"Could not save your result:\n{error}"
            )
            return

        window.destroy()

        messagebox.showinfo(
            "CASE SOLVED!",
            "Excellent detective work!\n\n"
            f"Correct suspect: {answer}\n"
            "Points earned: 100\n\n"
            + case["explanation"]
        )

        app.show_home()

    make_button(
        window,
        "SUBMIT FINAL VERDICT",
        submit
    ).pack(pady=20)
