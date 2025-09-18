import tkinter as tk
from tkinter import ttk, messagebox
import re
import math

# ---------------- Password Analysis ----------------
def password_strength(password):
    strength = 0
    pool_size = 0  # Used to estimate cracking time

    if len(password) >= 12:
        strength += 2
    elif len(password) >= 8:
        strength += 1

    if re.search(r"[a-z]", password):
        strength += 1
        pool_size += 26
    if re.search(r"[A-Z]", password):
        strength += 1
        pool_size += 26
    if re.search(r"[0-9]", password):
        strength += 1
        pool_size += 10
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        strength += 2
        pool_size += 32  # Approx number of special chars

    weaknesses = []
    suggestions = []

    if len(password) < 8:
        weaknesses.append("Too short (minimum 8 characters).")
        suggestions.append("Use at least 12–16 characters.")

    if not re.search(r"[A-Z]", password):
        weaknesses.append("No uppercase letters.")
        suggestions.append("Add uppercase letters (A–Z).")

    if not re.search(r"[0-9]", password):
        weaknesses.append("No numbers.")
        suggestions.append("Include digits (0–9).")

    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        weaknesses.append("No special characters.")
        suggestions.append("Add symbols (!, @, #, etc.).")

    if strength <= 2:
        remarks = "Weak Password"
        level = "weak"
    elif strength <= 4:
        remarks = "Moderate Password"
        level = "moderate"
    else:
        remarks = "Strong Password"
        level = "strong"

    # Estimate crack time
    if pool_size > 0:
        guesses = pool_size ** len(password)
        guesses_per_second = 1e10  # Assume 10 billion guesses per second
        seconds = guesses / guesses_per_second
        crack_time = convert_time(seconds)
    else:
        crack_time = "Instantly"

    return remarks, weaknesses, suggestions, crack_time, level


def convert_time(seconds):
    """Convert seconds into human-readable time."""
    intervals = (
        ('years', 31536000),
        ('days', 86400),
        ('hours', 3600),
        ('minutes', 60),
        ('seconds', 1),
    )
    result = []
    for name, count in intervals:
        value = seconds // count
        if value:
            seconds -= value * count
            result.append(f"{int(value)} {name}")
    return ', '.join(result) if result else "less than a second"


# ----------------- UI Logic -----------------
def analyze_password():
    pwd = entry.get()
    if not pwd:
        strength_bar["value"] = 0
        result_label.config(text="Please enter a password.", fg="lightgray")
        weaknesses_label.config(text="")
        suggestions_label.config(text="")
        cracktime_label.config(text="")
        return

    remarks, weaknesses, suggestions, crack_time, level = password_strength(pwd)

    # Progress bar and colors
    if level == "weak":
        strength_bar["value"] = 33
        strength_bar.configure(style="red.Horizontal.TProgressbar")
        result_label.config(fg="red")
    elif level == "moderate":
        strength_bar["value"] = 66
        strength_bar.configure(style="orange.Horizontal.TProgressbar")
        result_label.config(fg="orange")
    else:
        strength_bar["value"] = 100
        strength_bar.configure(style="green.Horizontal.TProgressbar")
        result_label.config(fg="green")

    result_label.config(text=f"Result: {remarks}")
    weaknesses_label.config(text="Weaknesses:\n" + ("\n".join(weaknesses) if weaknesses else "No major weaknesses."))
    suggestions_label.config(text="Suggestions:\n" + ("\n".join(suggestions) if suggestions else "Already strong."))
    cracktime_label.config(text=f"Estimated Time to Crack: {crack_time}")


def toggle_password():
    if entry.cget("show") == "*":
        entry.config(show="")
        toggle_btn.config(text="Hide")
    else:
        entry.config(show="*")
        toggle_btn.config(text="Show")


# ----------------- UI -----------------
root = tk.Tk()
root.title("Password Analyzer")
root.geometry("550x550")
root.configure(bg="#1e1e2f")

# Styles for progress bar
style = ttk.Style(root)
style.theme_use("clam")
style.configure("red.Horizontal.TProgressbar", troughcolor="#2b2b40", background="red", thickness=20)
style.configure("orange.Horizontal.TProgressbar", troughcolor="#2b2b40", background="orange", thickness=20)
style.configure("green.Horizontal.TProgressbar", troughcolor="#2b2b40", background="green", thickness=20)

title = tk.Label(root, text="Password Strength Checker", font=("Arial", 18, "bold"), fg="white", bg="#1e1e2f")
title.pack(pady=10)

label = tk.Label(root, text="Enter Password:", font=("Arial", 13), fg="lightgray", bg="#1e1e2f")
label.pack(pady=5)

frame = tk.Frame(root, bg="#1e1e2f")
frame.pack(pady=5)

entry = tk.Entry(frame, show="*", width=30, font=("Arial", 12), relief="solid", bd=2)
entry.grid(row=0, column=0, padx=5)

toggle_btn = tk.Button(frame, text="Show", command=toggle_password, bg="#444", fg="white", relief="flat")
toggle_btn.grid(row=0, column=1)

strength_bar = ttk.Progressbar(root, orient="horizontal", length=400, mode="determinate")
strength_bar.pack(pady=15)

btn = tk.Button(root, text="Analyze", command=analyze_password, bg="#4CAF50", fg="white",
                font=("Arial", 12, "bold"), width=20, height=2, relief="flat")
btn.pack(pady=10)

result_label = tk.Label(root, text="", font=("Arial", 13, "bold"), bg="#1e1e2f")
result_label.pack(pady=5)

weaknesses_label = tk.Label(root, text="", font=("Arial", 11), fg="white", bg="#1e1e2f", justify="left")
weaknesses_label.pack(pady=5)

suggestions_label = tk.Label(root, text="", font=("Arial", 11), fg="lightgray", bg="#1e1e2f", justify="left")
suggestions_label.pack(pady=5)

cracktime_label = tk.Label(root, text="", font=("Arial", 11, "italic"), fg="#00CED1", bg="#1e1e2f")
cracktime_label.pack(pady=10)

root.mainloop()
