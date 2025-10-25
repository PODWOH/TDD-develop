import tkinter as tk
from todo_mode import TodoList
import json


class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("to-do-list")
        self.root.geometry("200x300")
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)

        self.entry = tk.Entry(root)
        self.entry.pack()

        self.add_button = tk.Button(root, text="Add")
        self.add_button.pack()

        self.task_listbox = tk.Listbox(root)
        self.task_listbox.pack()

        self.model = TodoList()
        self.load_task_from_file()
        self.add_button.config(command=self.add_task)

        self.remove_button = tk.Button(root, text="del", command=self.remove_task)
        self.remove_button.pack()

        self.task_listbox.bind("<Double-1>", self.togle_task_status)



    def add_task(self):
        task_text = self.entry.get()
        if task_text:
            self.model.add_task(task_text)
            self.update_task_listbox()
            self.entry.delete(0, tk.END)

    def update_task_listbox(self):
        self.task_listbox.delete(0, tk.END)
        for task in self.model.get_tasks():
            status = "[x]" if task["completed"] else "[ ]"
            self.task_listbox.insert(tk.END, f"{status} {task['text']}")

    def remove_task(self):
        selected_index = self.task_listbox.curselection()
        if selected_index:
            task_to_remove = self.model.get_tasks()[selected_index[0]]
            self.model.remove_task(task_to_remove["text"])
            self.update_task_listbox()

    def togle_task_status(self, event):
        selected_index = self.task_listbox.curselection()
        if selected_index:
            task_to_toggle = self.model.get_tasks()[selected_index[0]]

            new_status = not task_to_toggle["completed"]
            task_to_toggle["completed"] = new_status

            self.update_task_listbox()

    def load_task_from_file(self):
        try:
            self.model.load_from_file("task.json")
            self.update_task_listbox()
        except Exception as e:
            print(f"err: {e}")

    def save_task_from_file(self):
        try:
            self.model.save_to_file("task.json")
        except Exception as e:
            print(f"err: {e}")

    def on_closing(self):
        self.save_task_from_file()
        self.root.destroy()