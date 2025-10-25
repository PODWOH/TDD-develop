
import json

class TodoList:

    def __init__(self):
        self.tasks = []

    def get_tasks(self):
        return self.tasks
    
    def add_task(self, task_text):
        task = {"text":task_text, "completed": False}
        self.tasks.append(task)

    def remove_task(self, task_text):
        for task in self.tasks:
            if task["text"] == task_text:
                self.tasks.remove(task)
                break
        
    def mark_task_completed(self, task_text):
        for task in self.tasks:
            if task["text"] == task_text:
                task["completed"] = True
                break

    def get_noncomplete_task(self):
        return [task for task in self.tasks if not task["completed"]]
        
    def save_to_file(self, filename):
        with open(filename, "w", encoding='utf-8') as f:
            json.dump(self.tasks, f, ensure_ascii=False)

    def load_from_file(self, filename):
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                self.tasks = json.load(f)
        except FileNotFoundError:
            # Если файла нет, начинаем с пустого списка
            self.tasks = []