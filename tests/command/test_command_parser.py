import unittest
from unittest.mock import patch


from vocabulary.parser.command_parser import *
from vocabulary.utils.errors import *

from vocabulary.search.method_strategy import SearchMethodStrategy


class CommandParserTest(unittest.TestCase):
    def test_simpleCommand_quit(self):
        parser = CommandParser()

        cmd = parser.parse("quit")

        self.assertIsInstance(cmd, QuitCommand)
        self.assertEqual(cmd.options, None)
        self.assertEqual(cmd.target, "")

    def test_simpleCommand_help(self):
        parser = CommandParser()

        cmd = parser.parse("help")

        self.assertIsInstance(cmd, HelpCommand)
        self.assertEqual(cmd.options, None)
        self.assertEqual(cmd.target, "")

    def test_simpleCommand_withColon(self):
        parser = CommandParser()

        cmd = parser.parse("quit:")

        self.assertIsInstance(cmd, QuitCommand)
        self.assertEqual(cmd.options, None)
        self.assertEqual(cmd.target, "")

    def test_command_withTarget(self):
        parser = CommandParser()

        cmd = parser.parse("add: target")

        self.assertIsInstance(cmd, NewBareCommand)
        self.assertEqual(cmd.options, None)
        self.assertEqual(cmd.target, "target")

    def test_UnknownCommand_simple(self):
        parser = CommandParser()

        bad_command_name = "sdfsfdr"

        with self.assertRaises(CommandNotFoundError) as e:
            parser.parse(bad_command_name)

        self.assertEqual(e.exception.cmd_name, "sdfsfdr")

    def test_UnknownCommand_withObject(self):
        parser = CommandParser()

        bad_command_name = "sdfsfdr: target"

        with self.assertRaises(CommandNotFoundError) as e:
            parser.parse(bad_command_name)

        self.assertEqual(e.exception.cmd_name, "sdfsfdr")

    def test_badlyFormattedCommand_tooManyColons(self):
        parser = CommandParser()

        bad_command_name = "add def: target:"

        with self.assertRaises(BadlyFormattedCommand) as e:
            parser.parse(bad_command_name)

    def test_commandWithObject_1option(self):
        parser = CommandParser()

        with patch.object(SearchMethodStrategy, "pick_method_for"):
            cmd = parser.parse("search gram=vb: target")

        self.assertIsInstance(cmd, SearchExplanationCommand)
        self.assertEqual(cmd.options, {"gram": "vb"})
        self.assertEqual(cmd.target, "target")

    def test_interpret_inputDisplay_createsCommand_display(self):
        parser = CommandParser()

        command = parser.parse("display: myword")

        self.assertIsInstance(command, DisplayCommand)
        self.assertEqual(command.target, "myword")

    def test_interpretInput_addDefinition_createsCommand_addDefinition(self):
        parser = CommandParser()

        command = parser.parse("add def: myword")

        self.assertIsInstance(command, AddDefinitionCommand)
        self.assertEqual(command.target, "myword")

    def test_interpretInput_new_createsCommand_newBare(self):
        parser = CommandParser()

        command = parser.parse("add: myword")

        self.assertIsInstance(command, NewBareCommand)
        self.assertEqual(command.target, "myword")

    def test_interpretInput_addIdiom_createsCommand_addIdiom(self):
        parser = CommandParser()

        command = parser.parse("add idiom: myword")

        self.assertIsInstance(command, AddIdiomCommand)
        self.assertEqual(command.target, "myword")

    def test_interpretInput_addDomain_createsCommand_addDomain(self):
        parser = CommandParser()

        command = parser.parse("add domain: new-domain-item")

        self.assertIsInstance(command, AddDomainCommand)
        self.assertEqual(command.target, "new-domain-item")

    def test_interpretInput_addStyle_createsCommand_addStyle(self):
        parser = CommandParser()

        command = parser.parse("add style: new-style-item")

        self.assertIsInstance(command, AddStyleCommand)
        self.assertEqual(command.target, "new-style-item")

    def test_interpretInput_addObject_createsCommand_addObject(self):
        parser = CommandParser()

        command = parser.parse("add object: new-object")

        self.assertIsInstance(command, AddObjectCommand)
        self.assertEqual(command.target, "new-object")

    def test_interpretInput_addParent_createsCommand_addParent(self):
        parser = CommandParser()

        command = parser.parse("add parent: add-parent")

        self.assertIsInstance(command, AddParentCommand)
        self.assertEqual(command.target, "add-parent")

    def test_interpretInput_addSubject_createsCommand_addSubject(self):
        parser = CommandParser()

        command = parser.parse("add subject: subject-name")

        self.assertIsInstance(command, AddSubjectCommand)
        self.assertEqual(command.target, "subject-name")

    def test_interpretInput_showDomain_createsCommand_showDomain(self):
        parser = CommandParser()

        command = parser.parse("show domains:")

        self.assertIsInstance(command, ShowDomainsCommand)

    def test_interpretInput_showStyle_createsCommand_showStyle(self):
        parser = CommandParser()

        command = parser.parse("show styles:")

        self.assertIsInstance(command, ShowStylesCommand)

    def test_interpretInput_showObjects_createsCommand_showObject(self):
        parser = CommandParser()

        command = parser.parse("show objects:")

        self.assertIsInstance(command, ShowObjectsCommand)

    def test_interpretInput_showParent_createsCommand_showParent(self):
        parser = CommandParser()

        command = parser.parse("show parents:")

        self.assertIsInstance(command, ShowParentCommand)

    def test_interpretInput_showSubject_createsCommand_showSubject(self):
        parser = CommandParser()

        command = parser.parse("show subjects:")

        self.assertIsInstance(command, ShowSubjectsCommand)

    def test_interpretInput_help_createsCommand_help(self):
        parser = CommandParser()

        command = parser.parse("help:")

        self.assertIsInstance(command, HelpCommand)

    def test_interpretInput_searchWord_createsCommand_searchWord(self):
        parser = CommandParser()

        with patch.object(SearchMethodStrategy, "pick_method_for"):
            command = parser.parse("search: myword")

        self.assertIsInstance(command, SearchExplanationCommand)
        self.assertEqual(command.target, "myword")

    def test_interpretInput_usageWord_createsCommand_usage(self):
        parser = CommandParser()

        with patch.object(SearchMethodStrategy, "pick_method_for"):
            command = parser.parse("usage: myword")

        self.assertIsInstance(command, UsageCommand)
        self.assertEqual(command.target, "myword")

    def test_interpretInput_list_createsCommand_list(self):
        parser = CommandParser()

        command = parser.parse("list:")

        self.assertIsInstance(command, ListCommand)

    def test_interpretInput_listWord_createsCommand_listWithWord(self):
        parser = CommandParser()

        command = parser.parse("list: myword")

        self.assertIsInstance(command, ListCommand)
        self.assertEqual(command.target, "myword")

    def test_interpretInput_vimWord_createsCommand_Vim(self):
        parser = CommandParser()

        command = parser.parse("vim: myword")

        self.assertIsInstance(command, VimCommand)
        self.assertEqual(command.target, "myword")

    def test_interpretInput_renameParent_createsCommand_renameParent(self):
        parser = CommandParser()

        command = parser.parse("rename parent: parent_old -> parent_new")

        self.assertIsInstance(command, RenameParentCommand)
        self.assertEqual(command.target, "parent_old -> parent_new")


if __name__ == "__main__":
    unittest.main()
