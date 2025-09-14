import unittest
from unittest.mock import patch, MagicMock
from main import Todo, TodoApp, TodoManager
from typing import List

class TestTodo(unittest.TestCase):

    def test_todo_creation_with_title(self):
        todo = Todo("Buy groceries")
        self.assertEqual(todo.getTitle(), "Buy groceries")
        self.assertFalse(todo.isDone())

    def test_todo_creation_with_empty_title_raises_value_error(self):
        with self.assertRaises(ValueError):
            Todo("")

    def test_todo_creation_with_whitespace_title_raises_value_error(self):
        with self.assertRaises(ValueError):
            Todo("   ")

    def test_todo_toggle(self):
        todo = Todo("Pay bills")
        todo.toggle()
        self.assertTrue(todo.isDone())
        todo.toggle()
        self.assertFalse(todo.isDone())

    def test_todo_is_done(self):
        todo = Todo("Do laundry")
        self.assertFalse(todo.isDone())
        todo.done = True
        self.assertTrue(todo.isDone())

    def test_todo_get_title(self):
        todo = Todo("Walk the dog")
        self.assertEqual(todo.getTitle(), "Walk the dog")

    def test_todo_str_representation_done(self):
        todo = Todo("Submit report")
        todo.done = True
        self.assertEqual(str(todo), "[\u2713] Submit report")

    def test_todo_str_representation_pending(self):
        todo = Todo("Call mom")
        self.assertEqual(str(todo), "[\u25cb] Call mom")

class TestTodoManager(unittest.TestCase):

    def setUp(self):
        self.manager = TodoManager()

    def test_add_todo(self):
        self.manager.addTodo("Buy milk")
        self.assertEqual(self.manager.getTodoCount(), 1)
        self.assertEqual(self.manager.getAllTodos()[0].getTitle(), "Buy milk")

    def test_add_todo_empty_title_raises_value_error(self):
        with self.assertRaises(ValueError):
            self.manager.addTodo("")

    def test_remove_todo(self):
        self.manager.addTodo("Clean room")
        self.manager.removeTodo(0)
        self.assertEqual(self.manager.getTodoCount(), 0)

    def test_remove_todo_index_out_of_bounds_raises_index_error(self):
        with self.assertRaises(IndexError):
            self.manager.removeTodo(0)

        self.manager.addTodo("Water plants")
        with self.assertRaises(IndexError):
            self.manager.removeTodo(1)
        with self.assertRaises(IndexError):
            self.manager.removeTodo(-1)

    def test_toggle_todo(self):
        self.manager.addTodo("Read a book")
        self.manager.toggleTodo(0)
        self.assertTrue(self.manager.getAllTodos()[0].isDone())
        self.manager.toggleTodo(0)
        self.assertFalse(self.manager.getAllTodos()[0].isDone())

    def test_toggle_todo_index_out_of_bounds_raises_index_error(self):
        with self.assertRaises(IndexError):
            self.manager.toggleTodo(0)

        self.manager.addTodo("Walk the cat")
        with self.assertRaises(IndexError):
            self.manager.toggleTodo(1)
        with self.assertRaises(IndexError):
            self.manager.toggleTodo(-1)

    def test_get_all_todos(self):
        self.manager.addTodo("Learn Python")
        self.manager.addTodo("Practice coding")
        todos = self.manager.getAllTodos()
        self.assertEqual(len(todos), 2)
        self.assertEqual(todos[0].getTitle(), "Learn Python")
        self.assertEqual(todos[1].getTitle(), "Practice coding")

    def test_get_pending_todos(self):
        self.manager.addTodo("Buy groceries")
        self.manager.addTodo("Pay bills")
        self.manager.toggleTodo(1)
        pending_todos = self.manager.getPendingTodos()
        self.assertEqual(len(pending_todos), 1)
        self.assertEqual(pending_todos[0].getTitle(), "Buy groceries")

    def test_get_todo_count(self):
        self.assertEqual(self.manager.getTodoCount(), 0)
        self.manager.addTodo("Do laundry")
        self.assertEqual(self.manager.getTodoCount(), 1)
        self.manager.addTodo("Wash car")
        self.assertEqual(self.manager.getTodoCount(), 2)

class TestTodoApp(unittest.TestCase):

    def setUp(self):
        self.manager = TodoManager()
        self.app = TodoApp(self.manager)

    @patch('builtins.input', side_effect=['1', 'Buy milk', '5'])
    @patch('builtins.print')
    def test_add_todo_through_app(self, mock_print, mock_input):
        self.app.start()
        self.assertEqual(self.manager.getTodoCount(), 1)
        self.assertEqual(self.manager.getAllTodos()[0].getTitle(), "Buy milk")
        mock_print.assert_called_with("Exiting application. Goodbye!")

    @patch('builtins.input', side_effect=['2', '1', '5'])
    @patch('builtins.print')
    def test_toggle_todo_through_app(self, mock_print, mock_input):
        self.manager.addTodo("Pay bills")
        self.app.start()
        self.assertTrue(self.manager.getAllTodos()[0].isDone())
        mock_print.assert_called_with("Exiting application. Goodbye!")

    @patch('builtins.input', side_effect=['3', '1', '5'])
    @patch('builtins.print')
    def test_remove_todo_through_app(self, mock_print, mock_input):
        self.manager.addTodo("Clean room")
        self.app.start()
        self.assertEqual(self.manager.getTodoCount(), 0)
        mock_print.assert_called_with("Exiting application. Goodbye!")

    @patch('builtins.input', side_effect=['4', '5'])
    @patch('builtins.print')
    def test_view_todos_through_app(self, mock_print, mock_input):
        self.manager.addTodo("Grocery shopping")
        self.app.start()
        mock_print.assert_called_with("Exiting application. Goodbye!")

    @patch('builtins.input', side_effect=['5'])
    @patch('builtins.print')
    def test_exit_app(self, mock_print, mock_input):
        self.app.start()
        mock_print.assert_called_with("Exiting application. Goodbye!")

    @patch('builtins.input', side_effect=['1', '', '5'])
    @patch('builtins.print')
    def test_add_todo_empty_title_through_app(self, mock_print, mock_input):
        self.app.start()
        mock_print.assert_called_with("Error: Todo title cannot be empty.")

    @patch('builtins.input', side_effect=['2', '1', '5'])
    @patch('builtins.print')
    def test_toggle_todo_index_out_of_bounds_through_app(self, mock_print, mock_input):
        self.app.start()
        mock_print.assert_called_with("Error: list index out of range")

    @patch('builtins.input', side_effect=['3', '1', '5'])
    @patch('builtins.print')
    def test_remove_todo_index_out_of_bounds_through_app(self, mock_print, mock_input):
        self.app.start()
        mock_print.assert_called_with("Error: list index out of range")

    @patch('builtins.input', side_effect=['6', '5'])
    @patch('builtins.print')
    def test_invalid_choice_through_app(self, mock_print, mock_input):
        self.app.start()
        mock_print.assert_called_with("Invalid choice. Please enter a number between 1 and 5.")

    @patch('builtins.input', side_effect=['2', 'abc', '1', '5'])
    @patch('builtins.print')
    def test_invalid_int_input(self, mock_print, mock_input):
        self.manager.addTodo("Valid todo")
        self.app.start()
        mock_print.assert_called_with("Invalid input. Please enter a number.")

    @patch('builtins.input', side_effect=['5'])
    @patch('builtins.print')
    def test_display_todos_empty(self, mock_print, mock_input):
        self.app.start()
        mock_print.assert_any_call("\nNo todos found!")

    @patch('builtins.input', side_effect=['5'])
    @patch('builtins.print')
    def test_display_todos_non_empty(self, mock_print, mock_input):
       self.manager.addTodo("Test display")
       self.app.start()
       mock_print.assert_any_call("1. [\u25cb] Test display")

    @patch('builtins.input', side_effect=['5'])
    @patch('builtins.print')
    def test_todo_app_init_with_default_manager(self, mock_print, mock_input):
        app = TodoApp()
        app.start()
        self.assertIsNotNone(app.manager)
        mock_print.assert_called_with("Exiting application. Goodbye!")

if __name__ == '__main__':
    unittest.main()