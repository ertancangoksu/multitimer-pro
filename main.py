
import tkinter as tk
from tkinter import messagebox

# Application settings
app = tk.Tk()
app.title("MultiTimer Pro")
app.geometry("900x600")
app.configure(bg="#10141F")
app.minsize(600, 500)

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
    fg="#FFFFFF",
    bg="#10141F"
)
title.pack(pady=20)

# Duration input container
input_frame = tk.Frame(app, bg="#10141F")
input_frame.pack(pady=10)


def create_input(label, default, column):
    tk.Label(
        input_frame,
        text=label,
        font=("Segoe UI", 12),
        fg="#94A3B8",
        bg="#10141F"
    ).grid(row=0, column=column, pady=5)

    entry = tk.Entry(
        input_frame,
        font=("Segoe UI", 22),
        width=5,
        justify="center",
        bg="#1C2434",
        fg="#FFFFFF",
        insertbackground="#FFFFFF",
        relief="flat"
    )

    entry.insert(0, default)
    entry.grid(row=1, column=column, padx=10, ipady=5)

    return entry


hours_entry = create_input("Hours", "00", 0)
minutes_entry = create_input("Minutes", "05", 1)
seconds_entry = create_input("Seconds", "00", 2)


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
            "Total duration must be greater than zero."
        )
        return

    pause_timer()

    initial_seconds = total
    remaining_seconds = total

    timer_label.config(fg="#FFFFFF")
    update_display()


# Set Timer button
set_button = tk.Button(
    app,
    text="Set Timer",
    command=set_timer,
    font=("Segoe UI", 12, "bold"),
    bg="#334155",
    fg="#FFFFFF",
    activebackground="#475569",
    activeforeground="#FFFFFF",
    relief="flat",
    cursor="hand2",
    width=15
)
set_button.pack(pady=15)

# Timer display
timer_label = tk.Label(
    app,
    text="00:05:00",
    font=("Segoe UI", 64, "bold"),
    fg="#FFFFFF",
    bg="#10141F"
)
timer_label.pack(pady=20)


def update_display():
    hours, remainder = divmod(remaining_seconds, 3600)
    minutes, seconds = divmod(remainder, 60)

    timer_label.config(
        text=f"{hours:02d}:{minutes:02d}:{seconds:02d}"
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
        timer_label.config(fg="#FFFFFF")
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
    timer_label.config(fg="#FFFFFF")
    update_display()


# Button container
button_frame = tk.Frame(app, bg="#10141F")
button_frame.pack(pady=15)


def create_button(text, command, color):
    button = tk.Button(
        button_frame,
        text=text,
        command=command,
        font=("Segoe UI", 14, "bold"),
        bg=color,
        fg="#FFFFFF",
        activebackground=color,
        activeforeground="#FFFFFF",
        relief="flat",
        cursor="hand2",
        width=10
    )
    button.pack(side="left", padx=8)


# Timer controls
create_button("Start", start_timer, "#2563EB")
create_button("Pause", pause_timer, "#D97706")
create_button("Reset", reset_timer, "#DC2626")

# Start the application
app.mainloop()
