
import tkinter as tk
from tkinter import messagebox, ttk

# Application colors
BG = "#10141F"
PANEL = "#1C2434"
WHITE = "#FFFFFF"
MUTED = "#94A3B8"
BLUE = "#2563EB"

# Application settings
app = tk.Tk()
app.title("MultiTimer Pro")
app.geometry("900x680")
app.minsize(600, 630)
app.configure(bg=BG)

# Timer settings
initial_seconds = 300
remaining_seconds = initial_seconds
running = False
after_id = None

# Application title
title = tk.Label(
    app,
    text="MultiTimer Pro",
    font=("Segoe UI", 28, "bold"),
    fg=WHITE,
    bg=BG
)
title.pack(pady=20)

# Duration inputs
input_frame = tk.Frame(app, bg=BG)
input_frame.pack(pady=5)


def create_input(label, default, column):
    tk.Label(
        input_frame,
        text=label,
        font=("Segoe UI", 12),
        fg=MUTED,
        bg=BG
    ).grid(row=0, column=column, pady=5)

    entry = tk.Entry(
        input_frame,
        font=("Segoe UI", 22),
        width=5,
        justify="center",
        bg=PANEL,
        fg=WHITE,
        insertbackground=WHITE,
        relief="flat"
    )

    entry.insert(0, default)
    entry.grid(row=1, column=column, padx=10, ipady=5)

    return entry


hours_entry = create_input("Hours", "00", 0)
minutes_entry = create_input("Minutes", "05", 1)
seconds_entry = create_input("Seconds", "00", 2)


def update_display():
    hours, remainder = divmod(remaining_seconds, 3600)
    minutes, seconds = divmod(remainder, 60)

    timer_label.config(
        text=f"{hours:02d}:{minutes:02d}:{seconds:02d}"
    )

    percentage = remaining_seconds / initial_seconds * 100

    progress_bar["value"] = percentage

    progress_label.config(
        text=f"{percentage:.0f}% remaining"
    )


def countdown():
    global remaining_seconds, running, after_id

    after_id = None

    if not running:
        return

    remaining_seconds -= 1
    update_display()

    if remaining_seconds > 0:
        after_id = app.after(1000, countdown)
    else:
        running = False
        timer_label.config(fg="#EF4444")


def start_timer():
    global running, after_id

    if not running and remaining_seconds > 0:
        running = True
        timer_label.config(fg=WHITE)
        after_id = app.after(1000, countdown)


def pause_timer():
    global running, after_id

    running = False

    if after_id is not None:
        app.after_cancel(after_id)
        after_id = None


def reset_timer():
    global remaining_seconds

    pause_timer()
    remaining_seconds = initial_seconds
    timer_label.config(fg=WHITE)
    update_display()


def set_timer():
    global initial_seconds, remaining_seconds

    try:
        hours = int(hours_entry.get())
        minutes = int(minutes_entry.get())
        seconds = int(seconds_entry.get())

        if not 0 <= hours <= 99:
            raise ValueError

        if not 0 <= minutes <= 59:
            raise ValueError

        if not 0 <= seconds <= 59:
            raise ValueError

        total = hours * 3600 + minutes * 60 + seconds

        if total <= 0:
            raise ValueError

    except ValueError:
        messagebox.showerror(
            "Invalid Duration",
            "Enter a valid duration.\n"
            "Hours: 0-99\n"
            "Minutes and seconds: 0-59\n"
            "Duration must be greater than zero."
        )
        return

    pause_timer()

    initial_seconds = total
    remaining_seconds = total

    timer_label.config(fg=WHITE)
    update_display()


def set_preset(total_minutes):
    hours, minutes = divmod(total_minutes, 60)

    for entry, value in (
        (hours_entry, hours),
        (minutes_entry, minutes),
        (seconds_entry, 0)
    ):
        entry.delete(0, tk.END)
        entry.insert(0, f"{value:02d}")

    set_timer()


# Reusable button function
def create_button(parent, text, command, color, width=10):
    button = tk.Button(
        parent,
        text=text,
        command=command,
        font=("Segoe UI", 12, "bold"),
        bg=color,
        fg=WHITE,
        activebackground=color,
        activeforeground=WHITE,
        relief="flat",
        cursor="hand2",
        width=width
    )

    return button


# Set Timer button
create_button(
    app, "Set Timer", set_timer, "#334155", 15
).pack(pady=12)

# Quick presets
tk.Label(
    app,
    text="QUICK PRESETS",
    font=("Segoe UI", 10, "bold"),
    fg=MUTED,
    bg=BG
).pack(pady=5)

preset_frame = tk.Frame(app, bg=BG)
preset_frame.pack(pady=5)

for minutes in [1, 5, 15, 30, 60]:
    create_button(
        preset_frame,
        f"{minutes} min",
        lambda value=minutes: set_preset(value),
        PANEL,
        7
    ).pack(side="left", padx=4, ipady=4)

# Timer display
timer_label = tk.Label(
    app,
    text="00:05:00",
    font=("Segoe UI", 64, "bold"),
    fg=WHITE,
    bg=BG
)
timer_label.pack(pady=15)

# Progress bar style
style = ttk.Style()
style.theme_use("clam")

style.configure(
    "Timer.Horizontal.TProgressbar",
    troughcolor="#334155",
    background="#3B82F6",
    bordercolor=BG,
    lightcolor="#3B82F6",
    darkcolor="#3B82F6",
    thickness=10
)

# Progress bar
progress_bar = ttk.Progressbar(
    app,
    style="Timer.Horizontal.TProgressbar",
    orient="horizontal",
    mode="determinate",
    maximum=100
)

progress_bar.pack(fill="x", padx=100, pady=5)

progress_label = tk.Label(
    app,
    text="100% remaining",
    font=("Segoe UI", 11),
    fg=MUTED,
    bg=BG
)
progress_label.pack(pady=5)

# Timer controls
button_frame = tk.Frame(app, bg=BG)
button_frame.pack(pady=20)

create_button(
    button_frame, "Start", start_timer, BLUE
).pack(side="left", padx=8, ipady=6)

create_button(
    button_frame, "Pause", pause_timer, "#D97706"
).pack(side="left", padx=8, ipady=6)

create_button(
    button_frame, "Reset", reset_timer, "#DC2626"
).pack(side="left", padx=8, ipady=6)

# Initialize and start application
update_display()
app.mainloop()
