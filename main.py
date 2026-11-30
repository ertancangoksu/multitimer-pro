
import tkinter as tk

# Create the main application window
app = tk.Tk()

# Window settings
app.title("MultiTimer Pro")
app.geometry("900x600")
app.configure(bg="#10141F")
app.minsize(600, 400)

# Application title
title = tk.Label(
    app,
    text="MultiTimer Pro",
    font=("Segoe UI", 28, "bold"),
    fg="#FFFFFF",
    bg="#10141F"
)

title.pack(pady=30)

# Start the application
app.mainloop()
