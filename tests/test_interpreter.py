import unittest

from src.application import Application
from src.cmd_add import AddCommand


class InterpreterTest(unittest.TestCase):

    def test_whenInputIs_add_returnAddCommand(self):
        app = Application()

        result = app.interpret("add:")

        self.assertIsInstance(result, AddCommand)


if __name__ == '__main__':
    unittest.main()
