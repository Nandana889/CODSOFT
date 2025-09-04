import tkinter as tk
from tkinter import ttk, messagebox
import random
import string

# Multicolour theme palette
BG_COLORS = ["#FFDEE9", "#B5FFFC", "#C9FFBF", "#FFFCB5", "#FFD6E0"]
BTN_COLOR = "#6A89CC"  # Revert button color to original blue
ENTRY_COLOR = "#F8EFBA"  # Revert entry color to original pastel
LABEL_COLOR = "#574B90"
PWD_COLOR = "#38ada9"

def generate_password(length, use_upper, use_lower, use_digits, use_symbols):
    chars = ""
    if use_upper:
        chars += string.ascii_uppercase
    if use_lower:
        chars += string.ascii_lowercase
    if use_digits:
        chars += string.digits
    if use_symbols:
        chars += string.punctuation
    if not chars:
        return ""
    return ''.join(random.choice(chars) for _ in range(length))

def on_generate():
    try:
        length = int(length_var.get())
        if length < 4 or length > 32:
            raise ValueError
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a length between 4 and 32.")
        return
    pwd = generate_password(
        length,
        upper_var.get(),
        lower_var.get(),
        digits_var.get(),
        symbols_var.get()
    )
    if not pwd:
        messagebox.showerror("No Options", "Select at least one character type.")
        return
    pwd_var.set(pwd)

root = tk.Tk()
root.title("Multicolour Password Generator")
root.geometry("400x350")
root.configure(bg=BG_COLORS[0])

# Multicolour background cycling
def cycle_bg(idx=0):
    root.configure(bg=BG_COLORS[idx % len(BG_COLORS)])
    root.after(1200, cycle_bg, idx+1)
cycle_bg()

style = ttk.Style()
style.configure("TButton", font=("Segoe UI", 12, "bold"), background=BTN_COLOR, foreground="white")
style.configure("TLabel", font=("Segoe UI", 11), background=BG_COLORS[0], foreground=LABEL_COLOR)

frame = tk.Frame(root, bg=BG_COLORS[1], bd=2, relief="groove")
frame.place(relx=0.5, rely=0.5, anchor="center", width=340, height=270)

ttk.Label(frame, text="Password Length:", background=BG_COLORS[1], foreground=LABEL_COLOR).place(x=20, y=20)
length_var = tk.StringVar(value="12")
length_entry = tk.Entry(frame, textvariable=length_var, bg=ENTRY_COLOR, fg=LABEL_COLOR, font=("Segoe UI", 11), width=5)
length_entry.place(x=160, y=20)

upper_var = tk.BooleanVar(value=True)
lower_var = tk.BooleanVar(value=True)
digits_var = tk.BooleanVar(value=True)
symbols_var = tk.BooleanVar(value=False)

tk.Checkbutton(frame, text="Uppercase", variable=upper_var, bg=BG_COLORS[1], fg="#2C3A47", font=("Segoe UI", 10)).place(x=20, y=60)
tk.Checkbutton(frame, text="Lowercase", variable=lower_var, bg=BG_COLORS[1], fg="#218c5c", font=("Segoe UI", 10)).place(x=120, y=60)
tk.Checkbutton(frame, text="Digits", variable=digits_var, bg=BG_COLORS[1], fg="#b71540", font=("Segoe UI", 10)).place(x=220, y=60)
tk.Checkbutton(frame, text="Symbols", variable=symbols_var, bg=BG_COLORS[1], fg="#f6b93b", font=("Segoe UI", 10)).place(x=20, y=90)

ttk.Button(frame, text="Generate Password", command=on_generate).place(x=100, y=130)

pwd_var = tk.StringVar()
pwd_entry = tk.Entry(
    frame,
    textvariable=pwd_var,
    bg=PWD_COLOR,
    fg="white",  # Revert password box text color to white
    font=("Consolas", 13, "bold"),
    width=28,
    justify="center"
)
pwd_entry.place(x=20, y=180)

root.mainloop()