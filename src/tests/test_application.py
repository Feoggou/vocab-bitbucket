import unittest
from unittest.mock import patch

from vocabulary.commands.command_parser import CommandParser
from vocabulary.commands.command import Command
from vocabulary.application import Application


class ApplicationTest(unittest.TestCase):

    def test_givenInputText_interpretExecuteAndDisplay(self):
        input_text = "dummy read input"
        output_text = "dummy result"
        cmd_object = Command()

        app = Application()

        with patch.object(CommandParser, "parse") as mock_parse:
            mock_parse.return_value = cmd_object
            with patch.object(Command, "execute", autospec=True) as mock_execute:
                mock_execute.return_value = output_text
                with patch.object(app, "_display", autospec=True):

                    app.process(input_text)

                    mock_parse.assert_called_once_with(input_text)
                    mock_execute.assert_called_once_with(cmd_object)
                    app._display.assert_called_once_with(output_text)


if __name__ == '__main__':
    unittest.main()
