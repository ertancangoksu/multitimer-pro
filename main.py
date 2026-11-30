
import tkinter as tk
from tkinter import ttk, messagebox
import time
import math
import winsound

# Application colors
BG = "#10141F"
PANEL = "#1C2434"
WHITE = "#FFFFFF"
MUTED = "#94A3B8"
BLUE = "#2563EB"
BORDER = "#334155"


def create_button(parent, text, command, color, width=8):
    return tk.Button(
        parent,
        text=text,
        command=command,
        font=("Segoe UI", 10, "bold"),
        bg=color,
        fg=WHITE,
        activebackground=color,
        activeforeground=WHITE,
        relief="flat",
        cursor="hand2",
        width=width
    )


class TimerCard(tk.Frame):

    def __init__(self, parent, name, on_remove):
        super().__init__(
            parent,
            bg=PANEL,
            padx=15,
            pady=12
        )

        self.initial_seconds = 300
        self.remaining_seconds = 300
        self.running = False
        self.after_id = None
        self.deadline = None
        self.on_remove = on_remove
        self.alarm_enabled = tk.BooleanVar(value=True)

        self.create_widgets()
        self.name_entry.insert(0, name)
        self.update_display()

    def create_widgets(self):

        # Timer name
        header = tk.Frame(self, bg=PANEL)
        header.pack(fill="x", pady=(0, 10))

        self.name_entry = tk.Entry(
            header,
            font=("Segoe UI", 13, "bold"),
            bg=PANEL,
            fg=WHITE,
            insertbackground=WHITE,
            relief="flat"
        )

        self.name_entry.pack(
            side="left",
            fill="x",
            expand=True
        )

        create_button(
            header,
            "Delete",
            self.remove_timer,
            "#991B1B",
            6
        ).pack(side="right")

        # Duration inputs
        input_frame = tk.Frame(self, bg=PANEL)
        input_frame.pack(pady=5)

        self.entries = []

        for column, (label, value) in enumerate([
            ("Hours", "00"),
            ("Minutes", "05"),
            ("Seconds", "00")
        ]):

            tk.Label(
                input_frame,
                text=label,
                font=("Segoe UI", 10),
                fg=MUTED,
                bg=PANEL
            ).grid(row=0, column=column)

            entry = tk.Entry(
                input_frame,
                font=("Segoe UI", 16),
                width=5,
                justify="center",
                bg=BG,
                fg=WHITE,
                insertbackground=WHITE,
                relief="flat"
            )

            entry.insert(0, value)
            entry.grid(
                row=1,
                column=column,
                padx=5,
                pady=5,
                ipady=4
            )

            self.entries.append(entry)

        create_button(
            self,
            "Set Timer",
            self.set_timer,
            BORDER,
            15
        ).pack(pady=5)

        # Quick presets
        preset_frame = tk.Frame(self, bg=PANEL)
        preset_frame.pack(pady=8)

        for minutes in [1, 5, 15, 30, 60]:
            create_button(
                preset_frame,
                f"{minutes}m",
                lambda value=minutes: self.set_preset(value),
                BORDER,
                5
            ).pack(side="left", padx=2, ipady=3)

        # Countdown display
        self.timer_label = tk.Label(
            self,
            text="00:05:00",
            font=("Segoe UI", 36, "bold"),
            fg=WHITE,
            bg=PANEL
        )

        self.timer_label.pack(pady=8)

        # Progress bar
        self.progress_bar = ttk.Progressbar(
            self,
            style="Timer.Horizontal.TProgressbar",
            mode="determinate",
            maximum=100
        )

        self.progress_bar.pack(
            fill="x",
            padx=10,
            pady=5
        )

        self.progress_label = tk.Label(
            self,
            text="100% remaining",
            font=("Segoe UI", 10),
            fg=MUTED,
            bg=PANEL
        )

        self.progress_label.pack()
        # Alarm control
        alarm_checkbox = tk.Checkbutton(
            self,
            text="Enable sound alarm",
            variable=self.alarm_enabled,
            font=("Segoe UI", 10),
            bg=PANEL,
            fg=WHITE,
            selectcolor=BG,
            activebackground=PANEL,
            activeforeground=WHITE,
            cursor="hand2"
        )

        alarm_checkbox.pack(pady=5)

        # Timer controls
        controls = tk.Frame(self, bg=PANEL)
        controls.pack(pady=12)

        create_button(
            controls, "Start", self.start_timer, BLUE
        ).pack(side="left", padx=4, ipady=5)

        create_button(
            controls, "Pause", self.pause_timer, "#D97706"
        ).pack(side="left", padx=4, ipady=5)

        create_button(
            controls, "Reset", self.reset_timer, "#DC2626"
        ).pack(side="left", padx=4, ipady=5)

    def update_display(self):

        total_seconds = math.ceil(self.remaining_seconds)

        hours, remainder = divmod(total_seconds, 3600)
        minutes, seconds = divmod(remainder, 60)

        self.timer_label.config(
            text=f"{hours:02d}:{minutes:02d}:{seconds:02d}"
        )

        percentage = (
            self.remaining_seconds / self.initial_seconds * 100
        )

        self.progress_bar["value"] = percentage

        self.progress_label.config(
            text=f"{percentage:.0f}% remaining"
        )

    def countdown(self):

        self.after_id = None

        if not self.running:
            return

        self.remaining_seconds = max(
            0, self.deadline - time.monotonic()
        )

        self.update_display()

        if self.remaining_seconds > 0:
            self.after_id = self.after(100, self.countdown)
        else:
            self.running = False
            self.deadline = None
            self.timer_label.config(fg="#EF4444")
            self.show_alarm()
    def show_alarm(self):

        timer_name = self.name_entry.get().strip() or "Timer"

        # Play alarm sound
        if self.alarm_enabled.get():
            try:
                winsound.PlaySound(
                    "SystemExclamation",
                    winsound.SND_ALIAS | winsound.SND_ASYNC
                )
            except RuntimeError:
                self.bell()

        # Create notification window
        notification = tk.Toplevel(self)
        notification.title("MultiTimer Pro - Alarm")
        notification.geometry("380x200")
        notification.configure(bg=BG)
        notification.resizable(False, False)
        notification.attributes("-topmost", True)

        tk.Label(
            notification,
            text="Time's Up!",
            font=("Segoe UI", 22, "bold"),
            fg="#FBBF24",
            bg=BG
        ).pack(pady=20)

        tk.Label(
            notification,
            text=f"{timer_name} has completed.",
            font=("Segoe UI", 12),
            fg=WHITE,
            bg=BG,
            wraplength=340
        ).pack()

        create_button(
            notification,
            "OK",
            notification.destroy,
            BLUE,
            12
        ).pack(pady=20, ipady=5)

    def start_timer(self):

        if self.running or self.remaining_seconds <= 0:
            return

        self.running = True

        self.deadline = (
            time.monotonic() + self.remaining_seconds
        )

        self.timer_label.config(fg=WHITE)
        self.countdown()

    def pause_timer(self):

        if self.running:
            self.remaining_seconds = max(
                0, self.deadline - time.monotonic()
            )

        self.running = False
        self.deadline = None

        if self.after_id is not None:
            self.after_cancel(self.after_id)
            self.after_id = None

        self.update_display()

        if self.remaining_seconds <= 0:
            self.timer_label.config(fg="#EF4444")

    def reset_timer(self):

        self.pause_timer()

        self.remaining_seconds = self.initial_seconds

        self.timer_label.config(fg=WHITE)
        self.update_display()

    def set_timer(self):

        try:
            hours, minutes, seconds = [
                int(entry.get()) for entry in self.entries
            ]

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
                "Duration must be greater than zero.",
                parent=self
            )
            return

        self.pause_timer()

        self.initial_seconds = total
        self.remaining_seconds = total

        self.timer_label.config(fg=WHITE)
        self.update_display()

    def set_preset(self, total_minutes):

        hours, minutes = divmod(total_minutes, 60)

        for entry, value in zip(
            self.entries,
            [hours, minutes, 0]
        ):
            entry.delete(0, tk.END)
            entry.insert(0, f"{value:02d}")

        self.set_timer()

    def remove_timer(self):

        self.pause_timer()
        self.on_remove(self)


class MultiTimerApp(tk.Tk):

    def __init__(self):
        super().__init__()

        self.title("MultiTimer Pro")
        self.geometry("1000x760")
        self.minsize(850, 550)
        self.configure(bg=BG)

        self.timers = []
        self.timer_count = 0
        self.max_timers = 6

        self.create_styles()
        self.create_layout()

        # Initial timers
        self.add_timer()
        self.add_timer()

    def create_styles(self):

        style = ttk.Style(self)
        style.theme_use("clam")

        style.configure(
            "Timer.Horizontal.TProgressbar",
            troughcolor=BORDER,
            background="#3B82F6",
            bordercolor=PANEL,
            lightcolor="#3B82F6",
            darkcolor="#3B82F6",
            thickness=8
        )

    def create_layout(self):

        # Application header
        header = tk.Frame(self, bg=BG)
        header.pack(fill="x", padx=25, pady=20)

        tk.Label(
            header,
            text="MultiTimer Pro",
            font=("Segoe UI", 25, "bold"),
            fg=WHITE,
            bg=BG
        ).pack(side="left")

        create_button(
            header,
            "+ Add Timer",
            self.add_timer,
            BLUE,
            14
        ).pack(side="right", ipady=7)

        # Footer
        footer = tk.Frame(self, bg=BG)
        footer.pack(side="bottom", fill="x", padx=25, pady=12)

        tk.Label(
            footer,
            text="Multi-Timer Dashboard",
            font=("Segoe UI", 10),
            fg=MUTED,
            bg=BG
        ).pack(side="left")

        self.status_label = tk.Label(
            footer,
            text="0 / 6 Timers",
            font=("Segoe UI", 10),
            fg="#4ADE80",
            bg=BG
        )

        self.status_label.pack(side="right")

        # Scrollable timer area
        container = tk.Frame(self, bg=BG)
        container.pack(fill="both", expand=True, padx=15)

        self.canvas = tk.Canvas(
            container,
            bg=BG,
            highlightthickness=0
        )

        scrollbar = ttk.Scrollbar(
            container,
            orient="vertical",
            command=self.canvas.yview
        )

        scrollbar.pack(side="right", fill="y")

        self.canvas.pack(
            side="left",
            fill="both",
            expand=True
        )

        self.canvas.configure(
            yscrollcommand=scrollbar.set
        )

        self.timer_frame = tk.Frame(self.canvas, bg=BG)

        self.window_id = self.canvas.create_window(
            (0, 0),
            window=self.timer_frame,
            anchor="nw"
        )

        self.timer_frame.bind(
            "<Configure>",
            self.update_scroll_region
        )

        self.canvas.bind(
            "<Configure>",
            self.resize_timer_area
        )

        for column in range(2):
            self.timer_frame.grid_columnconfigure(
                column,
                weight=1,
                uniform="timer"
            )

    def update_scroll_region(self, event):
        self.canvas.configure(
            scrollregion=self.canvas.bbox("all")
        )

    def resize_timer_area(self, event):
        self.canvas.itemconfigure(
            self.window_id,
            width=event.width
        )

    def add_timer(self):

        if len(self.timers) >= self.max_timers:
            messagebox.showinfo(
                "Timer Limit",
                "You can add up to 6 timers.",
                parent=self
            )
            return

        self.timer_count += 1

        timer = TimerCard(
            self.timer_frame,
            f"Timer {self.timer_count:02d}",
            self.remove_timer
        )

        self.timers.append(timer)
        self.refresh_layout()

    def remove_timer(self, timer):

        self.timers.remove(timer)
        timer.destroy()

        self.refresh_layout()

    def refresh_layout(self):

        for index, timer in enumerate(self.timers):

            timer.grid(
                row=index // 2,
                column=index % 2,
                padx=8,
                pady=8,
                sticky="nsew"
            )

        self.status_label.config(
            text=f"{len(self.timers)} / {self.max_timers} Timers"
        )


# Application entry point
if __name__ == "__main__":
    app = MultiTimerApp()
    app.mainloop()
