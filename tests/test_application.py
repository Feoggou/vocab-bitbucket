import unittest
from unittest import mock
from unittest.mock import patch, call

from src.command import Command
from src.application import Application


class ApplicationTest(unittest.TestCase):
    def test_givenInputText_interpretExecuteAndDisplay(self):
        input_text = "dummy read input"
        output_text = "dummy result"
        cmd_object = Command()

        app = Application()

        # should I use spec or spec_set or autospec?
        app.interpret = mock.Mock(return_value=cmd_object)
        app.execute = mock.Mock(return_value=output_text)
        app.display = mock.Mock()

        app.process(input_text)

        app.interpret.assert_called_once_with(input_text)
        app.execute.assert_called_once_with(cmd_object)
        app.display.assert_called_once_with(output_text)


if __name__ == '__main__':
    unittest.main()