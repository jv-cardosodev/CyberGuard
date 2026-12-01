import tkinter as tk
from ui import theme


def create_card(parent, title, value, color=None):
    frame = tk.Frame(
        parent,
        bg=theme.CARD,
        padx=18,
        pady=16,
        highlightbackground=theme.BORDER,
        highlightthickness=1
    )

    tk.Label(
        frame,
        text=title,
        bg=theme.CARD,
        fg=theme.TEXT_SECONDARY,
        font=("Segoe UI", 10)
    ).pack(anchor="w")

    tk.Label(
        frame,
        text=value,
        bg=theme.CARD,
        fg=color or theme.TEXT,
        font=("Segoe UI", 20, "bold")
    ).pack(anchor="w", pady=(8, 0))

    return frame


def create_button(parent, text, command=None, color=None):
    return tk.Button(
        parent,
        text=text,
        command=command,
        bg=color or theme.PRIMARY,
        fg="white",
        relief="flat",
        padx=14,
        pady=9,
        cursor="hand2",
        font=("Segoe UI", 10, "bold")
    )


def create_panel(parent, title=None):
    frame = tk.Frame(
        parent,
        bg=theme.CARD,
        padx=16,
        pady=16,
        highlightbackground=theme.BORDER,
        highlightthickness=1
    )

    if title:
        create_label(frame, title, size=12, bold=True).pack(
            anchor="w", pady=(0, 12)
        )

    return frame


def create_label(parent, text, size=10, color=None, bold=False):
    return tk.Label(
        parent,
        text=text,
        bg=theme.CARD,
        fg=color or theme.TEXT,
        font=("Segoe UI", size, "bold" if bold else "normal")
    )