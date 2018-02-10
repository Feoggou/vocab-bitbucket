import unittest
from unittest.mock import create_autospec, Mock

from vocabulary.command_parser import CommandParser
from vocabulary.command import Command
from vocabulary.application import Application, DisplayerFactory


class ApplicationTest(unittest.TestCase):
    @staticmethod
    def mockDisplayerCreator(returned_displayer=Mock()):
        mock_displayer_factory = create_autospec(spec=DisplayerFactory)
        mock_displayer_factory.create.return_value = returned_displayer

        return mock_displayer_factory

    @staticmethod
    def mockCommand(command_result: str=None):
        mock_command = create_autospec(spec=Command)
        mock_command.execute.return_value = command_result

        return mock_command

    @staticmethod
    def mockParserReturningCommand(returned_command):
        mock_parser = create_autospec(spec=CommandParser)
        mock_parser.parse.return_value = returned_command

        return mock_parser

    def test_givenTextAsInput_interpretsAndExecutesCommand_thenDisplaysResult(self):
        mock_command = self.mockCommand()
        mock_parser = self.mockParserReturningCommand(mock_command)

        app = Application(mock_parser, self.mockDisplayerCreator())
        app.process("<dummy read input>")

        mock_parser.parse.assert_called_once_with("<dummy read input>")
        mock_command.execute.assert_called_once_with()

    def test_whenCommandYieldsResult_willDisplayIt(self):
        mock_displayer = Mock()
        mock_command = self.mockCommand(command_result="a command result")
        mock_parser = self.mockParserReturningCommand(mock_command)
        mock_displayer_creator = self.mockDisplayerCreator(returned_displayer=mock_displayer)

        app = Application(mock_parser, mock_displayer_creator)
        app.process("a read input")

        mock_displayer_creator.create.assert_called_once_with("a command result")
        mock_displayer.execute.assert_called_once()

    def test_whenCommandYieldsNoResult_triesNotToDisplayIt(self):
        mock_displayer = Mock()
        mock_command = self.mockCommand(command_result=None)
        mock_parser = self.mockParserReturningCommand(returned_command=mock_command)
        mock_displayer_creator = self.mockDisplayerCreator(returned_displayer=mock_displayer)

        app = Application(mock_parser, mock_displayer_creator)
        app.process("<dummy read input>")

        mock_displayer.execute.assert_not_called()


if __name__ == '__main__':
    unittest.main()
