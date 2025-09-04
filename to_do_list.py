import tkinter as tk
from tkinter import messagebox, simpledialog

# Multi-color theme palette
THEME_COLORS = [
    "#FFB347",  # Orange
    "#77DD77",  # Green
    "#AEC6CF",  # Blue
    "#CBAACB",  # Purple
    "#FFD1DC",  # Pink
    "#FFFACD",  # Lemon
    "#B39EB5",  # Lavender
]

class ToDoListApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Multi-Color To-Do List")
        self.tasks = []  # Each task: {"text": str, "done": bool}
        self.color_index = 0

        self.frame = tk.Frame(root, bg="#222831")
        self.frame.pack(fill=tk.BOTH, expand=True)

        self.title_label = tk.Label(
            self.frame, text="My To-Do List", font=("Arial", 20, "bold"),
            bg="#222831", fg="#FFD369"
        )
        self.title_label.pack(pady=10)

        self.tasks_frame = tk.Frame(self.frame, bg="#222831")
        self.tasks_frame.pack(pady=10)

        self.entry = tk.Entry(self.frame, font=("Arial", 14), width=22)
        self.entry.pack(side=tk.LEFT, padx=(30, 5), pady=10)

        self.add_btn = tk.Button(
            self.frame, text="Add Task", font=("Arial", 12, "bold"),
            bg="#FFB347", fg="#222831", command=self.add_task
        )
        self.add_btn.pack(side=tk.LEFT, padx=5, pady=10)

        self.update_btn = tk.Button(
            self.frame, text="Update Task", font=("Arial", 12, "bold"),
            bg="#77DD77", fg="#222831", command=self.update_task
        )
        self.update_btn.pack(side=tk.LEFT, padx=5, pady=10)

        self.delete_btn = tk.Button(
            self.frame, text="Delete Task", font=("Arial", 12, "bold"),
            bg="#AEC6CF", fg="#222831", command=self.delete_task
        )
        self.delete_btn.pack(side=tk.LEFT, padx=5, pady=10)

        self.clear_btn = tk.Button(
            self.frame, text="Clear All", font=("Arial", 12, "bold"),
            bg="#FFD1DC", fg="#222831", command=self.clear_all_tasks
        )
        self.clear_btn.pack(side=tk.LEFT, padx=5, pady=10)

        self.selected_task_index = None
        self.refresh_tasks()

    def add_task(self):
        task_text = self.entry.get().strip()
        if task_text:
            self.tasks.append({"text": task_text, "done": False})
            self.entry.delete(0, tk.END)
            self.refresh_tasks()
        else:
            messagebox.showwarning("Input Error", "Please enter a task.")

    def update_task(self):
        if self.selected_task_index is not None:
            idx = self.selected_task_index
            new_task = simpledialog.askstring(
                "Update Task", "Edit your task:", initialvalue=self.tasks[idx]["text"]
            )
            if new_task:
                self.tasks[idx]["text"] = new_task.strip()
                self.refresh_tasks()
        else:
            messagebox.showwarning("Selection Error", "Please select a task to update.")

    def delete_task(self):
        if self.selected_task_index is not None:
            idx = self.selected_task_index
            del self.tasks[idx]
            self.selected_task_index = None
            self.refresh_tasks()
        else:
            messagebox.showwarning("Selection Error", "Please select a task to delete.")

    def clear_all_tasks(self):
        if self.tasks:
            confirm = messagebox.askyesno("Clear All", "Are you sure you want to delete all tasks?")
            if confirm:
                self.tasks.clear()
                self.selected_task_index = None
                self.refresh_tasks()
        else:
            messagebox.showinfo("Clear All", "No tasks to clear.")

    def refresh_tasks(self):
        for widget in self.tasks_frame.winfo_children():
            widget.destroy()

        self.check_vars = []
        for i, task in enumerate(self.tasks):
            var = tk.BooleanVar(value=task["done"])
            cb = tk.Checkbutton(
                self.tasks_frame,
                text=task["text"],
                variable=var,
                font=("Arial", 14),
                bg=THEME_COLORS[i % len(THEME_COLORS)],
                fg="#222831",
                selectcolor=THEME_COLORS[i % len(THEME_COLORS)],
                anchor="w",
                width=30,
                command=lambda idx=i, v=var: self.toggle_done(idx, v)
            )
            cb.pack(fill=tk.X, pady=2)
            cb.bind("<Button-1>", lambda e, idx=i: self.select_task(idx))
            self.check_vars.append(var)

    def toggle_done(self, idx, var):
        self.tasks[idx]["done"] = var.get()
        self.refresh_tasks()

    def select_task(self, idx):
        self.selected_task_index = idx

if __name__ == "__main__":
    root = tk.Tk()
    app = ToDoListApp(root)
    root.geometry("500x400")
    root.mainloop()