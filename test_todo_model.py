import unittest
from todo_mode import TodoList

class TestTodoList(unittest.TestCase):


    def test_creation(self):
        todo_list = TodoList()
        self.assertIsNotNone(todo_list)

    def test_initial_list_is_empty(self):
        todo_list = TodoList()

        self.assertEqual(todo_list.get_tasks(),[])

    def test_adding_task(self):
        todo_list = TodoList()
        todo_list.add_task("werny knigy")

        tasks = todo_list.get_tasks()
        self.assertEqual(tasks, [{"text": "werny knigy", "completed": False}])

    def test_adding_multiply_tasks(self):
        todo_list = TodoList()
        todo_list.add_task("zabrat")
        todo_list.add_task("vernut")
        self.assertEqual(todo_list.get_tasks(), [{"text": "zabrat", "completed": False},{"text": "vernut", "completed": False}])

    def test_removing_existing_task(self):
        todo_list = TodoList()
        todo_list.add_task("zabrat")
        todo_list.add_task("vernut")
        todo_list.remove_task("zabrat")
        self.assertEqual(todo_list.get_tasks(), [{"text": "vernut", "completed": False}])

    def test_removing_non_task(self):
        todo_list = TodoList()
        todo_list.add_task("zabrat")
        todo_list.remove_task("vernut")
        self.assertEqual(todo_list.get_tasks(), [{"text": "zabrat", "completed": False}])

    def test_marking_task_completed(self):
        todo_list = TodoList()
        todo_list.add_task("zabrat")
        todo_list.mark_task_completed("zabrat")
        tasks = todo_list.get_tasks()
        self.assertTrue(tasks[0]["completed"])
        self.assertEqual(tasks[0]["text"], "zabrat")

    def test_getting_noncomplete_tasks(self):
        todo_list = TodoList()
        todo_list.add_task("zabrat")
        todo_list.add_task("vernut")
        todo_list.mark_task_completed("zabrat")
        noncomplete_task = todo_list.get_noncomplete_task()
        self.assertEqual(noncomplete_task, [{"text": "vernut", "completed": False}])


if __name__=='__main':
    unittest.main()