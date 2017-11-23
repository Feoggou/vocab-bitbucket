import unittest
from unittest.mock import create_autospec, Mock

from vocabulary.command_parser import CommandParser
from vocabulary.command import Command
from vocabulary.application import Application, DisplayerFactory


class ApplicationTest(unittest.TestCase):
    def setUp(self):
        self.mock_parser = create_autospec(spec=CommandParser)
        self.mock_command = create_autospec(spec=Command)
        self.mock_parser.parse.return_value = self.mock_command

        self.mock_displayer_factory = create_autospec(spec=DisplayerFactory)
        self.mock_displayer = Mock()
        self.mock_displayer_factory.create.return_value = self.mock_displayer

    def test_givenTextAsInput_interpretsAndExecutesCommand_thenDisplaysResult(self):
        self.mock_command.execute.return_value = "<dummy command result>"

        app = Application(self.mock_parser, self.mock_displayer_factory)
        app.process("<dummy read input>")

        self.mock_displayer_factory.create.assert_called_once_with("<dummy command result>")
        self.mock_parser.parse.assert_called_once_with("<dummy read input>")
        self.mock_command.execute.assert_called_once_with()
        self.mock_displayer.execute.assert_called_once_with()

    def test_whenCommandYieldsNoResult_triesNotToDisplayIt(self):
        self.mock_command.execute.return_value = None

        app = Application(self.mock_parser, self.mock_displayer_factory)
        app.process("<dummy read input>")

        self.mock_displayer.execute.assert_not_called()


if __name__ == '__main__':
    unittest.main()
