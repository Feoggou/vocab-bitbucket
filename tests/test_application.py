import unittest
from unittest.mock import patch

from src.commands.command import Command
from src.commands.cmd_new_bare import NewBareCommand
from src.commands.cmd_new_def import NewDefCommand
from src.commands.cmd_new_idiom import NewIdiomCommand
from src.commands.cmd_add_def import AddDefCommand

from src.commands.cmd_add_categ import AddCategCommand
from src.commands.cmd_add_similar import AddSimilarCommand
from src.commands.cmd_add_applies import AddAppliesCommand

from src.commands.cmd_search import SearchCommand

from src.commands.cmd_show_categ import ShowCategCommand
from src.commands.cmd_show_similar import ShowSimilarCommand
from src.commands.cmd_show_applies import ShowAppliesCommand

from src.commands.cmd_add_idioms import AddIdiomsCommand

from src.commands.cmd_display import DisplayCommand
from src.commands.cmd_help import HelpCommand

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

    def test_interpretInput_newDef_createsCommand_newDef_withWord(self):
        app = Application()

        command = app.interpret("new def: myword")

        self.assertIsInstance(command, NewDefCommand)
        self.assertEqual(command.root_word, "myword")

    def test_interpretInput_newIdiom_createsCommand_newIdiom_withWord(self):
        app = Application()

        command = app.interpret("new idiom: myword")

        self.assertIsInstance(command, NewIdiomCommand)
        self.assertEqual(command.root_word, "myword")

    def test_interpretInput_addDef_createsCommand_addDef(self):
        app = Application()

        command = app.interpret("add def: myword")

        self.assertIsInstance(command, AddDefCommand)
        self.assertEqual(command.root_word, "myword")

    def test_interpretInput_new_createsCommand_newBare(self):
        app = Application()

        command = app.interpret("new: myword")

        self.assertIsInstance(command, NewBareCommand)
        self.assertEqual(command.root_word, "myword")

    def test_interpretInput_addIdiom_createsCommand_addIdiom(self):
        app = Application()

        command = app.interpret("add idiom: myword")

        self.assertIsInstance(command, AddIdiomsCommand)
        self.assertEqual(command.root_word, "myword")

    def test_interpretInput_addCateg_createsCommand_addCateg(self):
        app = Application()

        command = app.interpret("add categ: new-categ-item")

        self.assertIsInstance(command, AddCategCommand)
        self.assertEqual(command.categ_name, "new-categ-item")

    def test_interpretInput_addSimilar_createsCommand_addSimilar(self):
        app = Application()

        command = app.interpret("add similar: add-similar")

        self.assertIsInstance(command, AddSimilarCommand)
        self.assertEqual(command.similar_name, "add-similar")

    def test_interpretInput_addApplies_createsCommand_addAppliesTo(self):
        app = Application()

        command = app.interpret("add applies: add-applies")

        self.assertIsInstance(command, AddAppliesCommand)
        self.assertEqual(command.applies_name, "add-applies")

    def test_interpretInput_showCateg_createsCommand_showCateg(self):
        app = Application()

        command = app.interpret("show categ:")

        self.assertIsInstance(command, ShowCategCommand)

    def test_interpretInput_showSimilar_createsCommand_showSimilar(self):
        app = Application()

        command = app.interpret("show similar:")

        self.assertIsInstance(command, ShowSimilarCommand)

    def test_interpretInput_showApplies_createsCommand_showAppliesTo(self):
        app = Application()

        command = app.interpret("show applies:")

        self.assertIsInstance(command, ShowAppliesCommand)

    def test_interpretInput_help_createsCommand_help(self):
        app = Application()

        command = app.interpret("help:")

        self.assertIsInstance(command, HelpCommand)

    def test_interpretInput_searchWord_createsCommand_showWord(self):
        app = Application()

        command = app.interpret("search: myword")

        self.assertIsInstance(command, SearchCommand)
        self.assertEqual(command.word, "myword")


if __name__ == '__main__':
    unittest.main()
