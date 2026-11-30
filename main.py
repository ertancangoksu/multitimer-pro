
import tkinter as tk

# Application settings
app = tk.Tk()
app.title("MultiTimer Pro")
app.geometry("900x600")
app.configure(bg="#10141F")
app.minsize(600, 400)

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
title.pack(pady=30)

# Timer display
timer_label = tk.Label(
    app,
    text="05:00",
    font=("Segoe UI", 64, "bold"),
    fg="#FFFFFF",
    bg="#10141F"
)
timer_label.pack(pady=30)


def update_display():
    minutes, seconds = divmod(remaining_seconds, 60)
    timer_label.config(text=f"{minutes:02d}:{seconds:02d}")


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
