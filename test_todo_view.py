import unittest
import tkinter as tk
from todo_view import TodoApp
from todo_mode import TodoList
import os
import json
import tempfile

class TestTodoApp(unittest.TestCase):

    def setUp(self):
        self.temp_file = tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False)
        self.temp_file.close()
        
    def tearDown(self):
        if os.path.exists(self.temp_file.name):
            os.unlink(self.temp_file.name)

    def test_window_creation(self):
        root = tk.Tk()

        app = TodoApp(root)
        self.assertEqual(root.title(), "to-do-list")
        root.destroy()

    def test_widget_creating(self):
        root = tk.Tk()
        app = TodoApp(root)
        self.assertIsInstance(app.entry, tk.Entry)
        self.assertIsInstance(app.add_button,tk.Button)
        self.assertIsInstance(app.task_listbox, tk.Listbox)

        root.destroy()

    def test_adding_task_via_gui(self):
        root = tk.Tk()
        app = TodoApp(root)
        app.model = TodoList()
        
        app.entry.insert(0, "new task")
        app.add_button.invoke()

        self.assertEqual(app.model.get_tasks()[0]["text"], "new task")
        tasks_in_listbox = app.task_listbox.get(0, tk.END)
        self.assertIn("[ ] new task", tasks_in_listbox)

        root.destroy()

    def test_removing_task_via_gui(self):
        root = tk.Tk()
        app = TodoApp(root)
        app.model = TodoList()

        app.model.add_task("zabrat")
        app.update_task_listbox()

        app.task_listbox.selection_set(0)
        app.remove_button.invoke()

        self.assertEqual(app.model.get_tasks(), [])
        self.assertEqual(app.task_listbox.size(), 0)

        root.destroy()

    def test_marking_task_completed(self):
        root = tk.Tk()
        app = TodoApp(root)
        app.model = TodoList()
        app.model.add_task("zabrat")
        app.update_task_listbox()

        app.task_listbox.selection_set(0)

        class MockEvent:
            pass
        
        app.togle_task_status(MockEvent())

        self.assertTrue(app.model.get_tasks()[0]["completed"])
        root.destroy()

    def test_saving_task(self):
        todo_list = TodoList()
        todo_list.add_task("zabrat")
        todo_list.add_task("vernut")
        todo_list.mark_task_completed("zabrat")

        todo_list.save_to_file("task.json")

        self.assertTrue(os.path.exists("task.json"))

    def test_app_load_adn_save(self):
        root = tk.Tk()
        app = TodoApp(root)

        
        app.load_task_from_file()

        loaded_task = app.model.get_tasks()
        self.assertEqual(len(loaded_task), 2)
        self.assertEqual(loaded_task[0]["text"], "zabrat")
        self.assertTrue(loaded_task[0]["completed"])

        self.assertEqual(loaded_task[1]["text"], "vernut")
        self.assertFalse(loaded_task[1]["completed"])

        app.model.add_task("potrogat travu")
        app.save_task_from_file()

        with open("task.json", "r", encoding="utf-8") as f:
            saved_tasks = json.load(f)

        self.assertEqual(len(saved_tasks), 3)
        self.assertEqual(saved_tasks[2]["text"], "potrogat travu")
        self.assertFalse(saved_tasks[2]["completed"])
        
        root.destroy()

    def test_load_task(self):

        todo_list = TodoList()
        todo_list.load_from_file("tasks.json")

        loaded_tasks = todo_list.get_tasks()
        self.assertEqual(len(loaded_tasks), 2)
        self.assertEqual(loaded_tasks[0]["text"], "zabrat")
        self.assertTrue(loaded_tasks[0]["completed"])

        self.assertEqual(loaded_tasks[1]["text"], "vernut")
        self.assertFalse(loaded_tasks[1]["completed"])


        



if __name__ == '__main__':
    unittest.main()
