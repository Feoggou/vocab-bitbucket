import unittest
from unittest.mock import patch

from vocabulary.commands.command import Command
from vocabulary.commands.cmd_new_bare import NewBareCommand
from vocabulary.commands.cmd_add_def import AddDefCommand

from vocabulary.commands.cmd_add_categ import AddCategCommand
from vocabulary.commands.cmd_add_similar import AddSimilarCommand
from vocabulary.commands.cmd_add_applies import AddAppliesCommand

from vocabulary.commands.cmd_search_definition import SearchDefinitionCommand
from vocabulary.commands.cmd_usage import UsageCommand

from vocabulary.commands.cmd_show_categ import ShowCategCommand
from vocabulary.commands.cmd_show_similar import ShowSimilarCommand
from vocabulary.commands.cmd_show_applies import ShowAppliesCommand

from vocabulary.commands.cmd_add_idioms import AddIdiomsCommand

from vocabulary.commands.cmd_display import DisplayCommand
from vocabulary.commands.cmd_help import HelpCommand
from vocabulary.commands.cmd_list import ListCommand
from vocabulary.commands.cmd_vim import VimCommand

from vocabulary.search_method_strategy import SearchMethodStrategy

from vocabulary.application import Application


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
        self.assertEqual(command.object, "myword")

    def test_interpretInput_addDef_createsCommand_addDef(self):
        app = Application()

        command = app.interpret("add def: myword")

        self.assertIsInstance(command, AddDefCommand)
        self.assertEqual(command.object, "myword")

    def test_interpretInput_new_createsCommand_newBare(self):
        app = Application()

        command = app.interpret("add: myword")

        self.assertIsInstance(command, NewBareCommand)
        self.assertEqual(command.root_word, "myword")

    def test_interpretInput_addIdiom_createsCommand_addIdiom(self):
        app = Application()

        command = app.interpret("add idiom: myword")

        self.assertIsInstance(command, AddIdiomsCommand)
        self.assertEqual(command.object, "myword")

    def test_interpretInput_addCateg_createsCommand_addCateg(self):
        app = Application()

        command = app.interpret("add categ: new-categ-item")

        self.assertIsInstance(command, AddCategCommand)
        self.assertEqual(command.object, "new-categ-item")

    def test_interpretInput_addSimilar_createsCommand_addSimilar(self):
        app = Application()

        command = app.interpret("add similar: add-similar")

        self.assertIsInstance(command, AddSimilarCommand)
        self.assertEqual(command.object, "add-similar")

    def test_interpretInput_addApplies_createsCommand_addAppliesTo(self):
        app = Application()

        command = app.interpret("add applies: add-applies")

        self.assertIsInstance(command, AddAppliesCommand)
        self.assertEqual(command.object, "add-applies")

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

    def test_interpretInput_searchWord_createsCommand_searchWord(self):
        app = Application()

        with patch.object(SearchMethodStrategy, "pick_method_for"):
            command = app.interpret("search: myword")

        self.assertIsInstance(command, SearchDefinitionCommand)
        self.assertEqual(command.object, "myword")

    def test_interpretInput_usageWord_createsCommand_usage(self):
        app = Application()

        with patch.object(SearchMethodStrategy, "pick_method_for"):
            command = app.interpret("usage: myword")

        self.assertIsInstance(command, UsageCommand)
        self.assertEqual(command.object, "myword")

    def test_interpretInput_list_createsCommand_list(self):
        app = Application()

        command = app.interpret("list:")

        self.assertIsInstance(command, ListCommand)

    def test_interpretInput_listWord_createsCommand_listWithWord(self):
        app = Application()

        command = app.interpret("list: myword")

        self.assertIsInstance(command, ListCommand)
        self.assertEqual(command.object, "myword")

    def test_interpretInput_vimWord_createsCommand_Vim(self):
        app = Application()

        command = app.interpret("vim: myword")

        self.assertIsInstance(command, VimCommand)
        self.assertEqual(command.object, "myword")


if __name__ == '__main__':
    unittest.main()
