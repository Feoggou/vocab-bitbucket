import unittest
from unittest.mock import patch

from src.command import Command
from src.cmd_new_def import AddDefCommand
from src.cmd_new_idiom import AddIdiomCommand
from src.cmd_update_def import UpdateDefCommand
from src.cmd_update_idioms import UpdateIdiomsCommand

from src.cmd_display import DisplayCommand
from src.application import Application


class ApplicationTest(unittest.TestCase):

    def test_givenInputText_interpretExecuteAndDisplay(self):
        input_text = "dummy read input"
        output_text = "dummy result"
        cmd_object = Command()

        app = Application()

        with patch.object(app, "interpret", autospec=True) as mock_interpret:
            mock_interpret.return_value = cmd_object
            with patch.object(app, "execute", autospec=True) as mock_execute:
                mock_execute.return_value = output_text
                with patch.object(app, "display", autospec=True):

                    app.process(input_text)

                    app.interpret.assert_called_once_with(input_text)
                    app.execute.assert_called_once_with(cmd_object)
                    app.display.assert_called_once_with(output_text)

    def test_execute_callsCommandExecute(self):
        app = Application()
        cmd_object = Command()

        expected_result = "dummy_result"

        with patch.object(Command, "execute") as mock_exec:
            mock_exec.return_value = expected_result

            result = app.execute(cmd_object)

        mock_exec.assert_called_once()
        self.assertEqual(result, expected_result)

    def test_interpret_inputDisplay_createsCommand_display(self):
        app = Application()

        command = app.interpret("display: myword")

        self.assertIsInstance(command, DisplayCommand)
        self.assertEqual(command.word_name, "myword")

    def test_interpretInput_addDef_createsCommand_addDef_withWord(self):
        app = Application()

        command = app.interpret("add def: myword")

        self.assertIsInstance(command, AddDefCommand)
        self.assertEqual(command.root_word, "myword")

    def test_interpretInput_addIdiom_createsCommand_addIdiom_withWord(self):
        app = Application()

        command = app.interpret("add idiom: myword")

        self.assertIsInstance(command, AddIdiomCommand)
        self.assertEqual(command.root_word, "myword")

    def test_interpretInput_updateDef_createsCommand_updateDef(self):
        app = Application()

        command = app.interpret("update def: myword")

        self.assertIsInstance(command, UpdateDefCommand)
        self.assertEqual(command.root_word, "myword")

    def test_interpretInput_updateIdiom_createsCommand_updateIdiom(self):
        app = Application()

        command = app.interpret("update idiom: myword")

        self.assertIsInstance(command, UpdateIdiomsCommand)
        self.assertEqual(command.root_word, "myword")


if __name__ == '__main__':
    unittest.main()
