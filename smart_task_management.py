import tkinter as tk
from tkinter import messagebox


# Model
class Task:
    def __init__(self, title, category, priority):
        self.__title = title
        self.__category = category
        self.__priority = priority
        self.__status = "Pending"

    def get_title(self):
        return self.__title

    def get_category(self):
        return self.__category

    def get_priority(self):
        return self.__priority

    def get_status(self):
        return self.__status

    def toggle_status(self):
        self.__status = "Completed" if self.__status == "Pending" else "Pending"


# Logic
class TaskManager:
    def __init__(self):
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)

    def delete_task(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks.pop(index)

    def toggle_task_status(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks[index].toggle_status()

    def get_filtered_tasks(self, filter_type):
        if filter_type == "Pending":
            return [t for t in self.tasks if t.get_status() == "Pending"]
        if filter_type == "Completed":
            return [t for t in self.tasks if t.get_status() == "Completed"]
        return self.tasks


# GUI
class SmartTaskApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Smart Task Manager")
        self.root.geometry("520x480")
        self.root.config(bg="#f2f4f8")

        self.manager = TaskManager()

        font_label = ("Segoe UI", 10)
        font_input = ("Segoe UI", 11)
        font_button = ("Segoe UI", 10, "bold")

        # Title
        tk.Label(
            root, text="SMART TASK MANAGER",
            font=("Segoe UI", 14, "bold"),
            bg="#f2f4f8"
        ).pack(pady=10)

        frame_input = tk.Frame(root, bg="#f2f4f8")
        frame_input.pack()

        # Input
        tk.Label(frame_input, text="Task", font=font_label, bg="#f2f4f8").grid(row=0, column=0, sticky="w")
        self.entry_title = tk.Entry(frame_input, width=30, font=font_input)
        self.entry_title.grid(row=0, column=1, pady=2)

        tk.Label(frame_input, text="Category", font=font_label, bg="#f2f4f8").grid(row=1, column=0, sticky="w")
        self.category_var = tk.StringVar(value="Academic")
        tk.OptionMenu(frame_input, self.category_var, "Academic", "Personal", "Other").grid(row=1, column=1, sticky="w")

        tk.Label(frame_input, text="Priority", font=font_label, bg="#f2f4f8").grid(row=2, column=0, sticky="w")
        self.priority_var = tk.StringVar(value="Low")
        tk.OptionMenu(frame_input, self.priority_var, "Low", "Medium", "High").grid(row=2, column=1, sticky="w")

        # Buttons
        frame_button = tk.Frame(root, bg="#f2f4f8")
        frame_button.pack(pady=10)

        tk.Button(
            frame_button, text="Add Task",
            bg="#4a90e2", fg="white",
            font=font_button, width=12,
            command=self.add_task
        ).grid(row=0, column=0, padx=5)

        tk.Button(
            frame_button, text="Toggle Status",
            bg="#50c878", fg="white",
            font=font_button, width=12,
            command=self.toggle_status
        ).grid(row=0, column=1, padx=5)

        tk.Button(
            frame_button, text="Delete Task",
            bg="#e74c3c", fg="white",
            font=font_button, width=12,
            command=self.delete_task
        ).grid(row=0, column=2, padx=5)

        # Filter
        frame_filter = tk.Frame(root, bg="#f2f4f8")
        frame_filter.pack()

        tk.Label(frame_filter, text="Filter:", bg="#f2f4f8").grid(row=0, column=0)
        self.filter_var = tk.StringVar(value="All")
        tk.OptionMenu(
            frame_filter, self.filter_var,
            "All", "Pending", "Completed",
            command=lambda _: self.update_listbox()
        ).grid(row=0, column=1)

        # Listbox
        self.listbox = tk.Listbox(
            root, width=60, height=10,
            font=("Consolas", 10)
        )
        self.listbox.pack(pady=10)

    def add_task(self):
        title = self.entry_title.get()
        if title == "":
            messagebox.showwarning("Warning", "Task title cannot be empty!")
            return

        task = Task(
            title,
            self.category_var.get(),
            self.priority_var.get()
        )
        self.manager.add_task(task)
        self.entry_title.delete(0, tk.END)
        self.update_listbox()

    def delete_task(self):
        try:
            index = self.listbox.curselection()[0]
            self.manager.delete_task(index)
            self.update_listbox()
        except IndexError:
            messagebox.showwarning("Warning", "Select a task!")

    def toggle_status(self):
        try:
            index = self.listbox.curselection()[0]
            self.manager.toggle_task_status(index)
            self.update_listbox()
        except IndexError:
            messagebox.showwarning("Warning", "Select a task!")

    def update_listbox(self):
        self.listbox.delete(0, tk.END)
        tasks = self.manager.get_filtered_tasks(self.filter_var.get())

        for i, task in enumerate(tasks):
            text = f"[{task.get_status()}] {task.get_title()} ({task.get_category()}) - {task.get_priority()}"
            self.listbox.insert(tk.END, text)

            if task.get_priority() == "High":
                self.listbox.itemconfig(i, fg="red")
            elif task.get_priority() == "Medium":
                self.listbox.itemconfig(i, fg="orange")
            else:
                self.listbox.itemconfig(i, fg="green")


# Main
if __name__ == "__main__":
    root = tk.Tk()
    app = SmartTaskApp(root)
    root.mainloop()