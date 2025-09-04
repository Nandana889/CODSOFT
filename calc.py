import tkinter as tk
from tkinter import ttk, messagebox

# Single violet background color
BG_COLOR = "#6A2C70"
BTN_COLOR = "#6A2C70"
ENTRY_COLOR = "#060606"
LABEL_COLOR = "#F9F9F9"
RESULT_COLOR = "#F08A5D"

def calculate():
    try:
        num1 = float(num1_var.get())
        num2 = float(num2_var.get())
        op = operation_var.get()
        if op == "+":
            result = num1 + num2
        elif op == "-":
            result = num1 - num2
        elif op == "*":
            result = num1 * num2
        elif op == "/":
            if num2 == 0:
                raise ZeroDivisionError
            result = num1 / num2
        else:
            messagebox.showerror("Invalid Operation", "Choose a valid operation.")
            return
        result_var.set(f"Result: {result}")
    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid numbers.")
    except ZeroDivisionError:
        messagebox.showerror("Math Error", "Cannot divide by zero.")

root = tk.Tk()
root.title("Violet Calculator")
root.geometry("350x300")
root.configure(bg=BG_COLOR)

style = ttk.Style()
style.configure("TButton", font=("Segoe UI", 12, "bold"), background=BTN_COLOR, foreground="white")
style.configure("TLabel", font=("Segoe UI", 11), background=BG_COLOR, foreground=LABEL_COLOR)

frame = tk.Frame(root, bg=BG_COLOR, bd=2, relief="groove")
frame.place(relx=0.5, rely=0.5, anchor="center", width=280, height=220)

ttk.Label(frame, text="First Number:", background=BG_COLOR, foreground=LABEL_COLOR).place(x=20, y=20)
num1_var = tk.StringVar()
num1_entry = tk.Entry(frame, textvariable=num1_var, bg=ENTRY_COLOR, fg=LABEL_COLOR, font=("Segoe UI", 11), width=10)
num1_entry.place(x=130, y=20)

ttk.Label(frame, text="Second Number:", background=BG_COLOR, foreground=LABEL_COLOR).place(x=20, y=60)
num2_var = tk.StringVar()
num2_entry = tk.Entry(frame, textvariable=num2_var, bg=ENTRY_COLOR, fg=LABEL_COLOR, font=("Segoe UI", 11), width=10)
num2_entry.place(x=130, y=60)

ttk.Label(frame, text="Operation:", background=BG_COLOR, foreground=LABEL_COLOR).place(x=20, y=100)
operation_var = tk.StringVar(value="+")
op_menu = ttk.Combobox(frame, textvariable=operation_var, values=["+", "-", "*", "/"], font=("Segoe UI", 11), width=8, state="readonly")
op_menu.place(x=130, y=100)

ttk.Button(frame, text="Calculate", command=calculate).place(x=90, y=140)

result_var = tk.StringVar()
result_entry = tk.Entry(frame, textvariable=result_var, bg=RESULT_COLOR, fg="black", font=("Consolas", 12, "bold"), width=22, justify="center", state="readonly")
result_entry.place(x=20, y=180)

root.mainloop()