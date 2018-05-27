import unittest
from unittest.mock import patch

from vocabulary.parser.command_parser import *
from vocabulary.utils.errors import *

from vocabulary.search.method_strategy import SearchMethodStrategy


class CommandParserTest(unittest.TestCase):
    def test_canParserCommand_quit(self):
        parser = CommandParser()

        cmd = parser.parse("quit")

        self.assertIsInstance(cmd, QuitCommand)
        self.assertEqual(cmd.options, {})
        self.assertEqual(cmd.target, "")

    def test_canParseCommand_help(self):
        parser = CommandParser()

        cmd = parser.parse("help")

        self.assertIsInstance(cmd, HelpCommand)
        self.assertEqual(cmd.options, {})
        self.assertEqual(cmd.target, "")

    def test_canParseCommand_withColon(self):
        parser = CommandParser()

        cmd = parser.parse("quit:")

        self.assertIsInstance(cmd, QuitCommand)
        self.assertEqual(cmd.options, {})
        self.assertEqual(cmd.target, "")

    def test_canParsecommand_withTarget(self):
        parser = CommandParser()

        cmd = parser.parse("add: target")

        self.assertIsInstance(cmd, NewBareCommand)
        self.assertEqual(cmd.options, {})
        self.assertEqual(cmd.target, "target")

    def test_canParseAnUnknownCommand(self):
        parser = CommandParser()

        bad_command_name = "sdfsfdr"

        with self.assertRaises(CommandNotFoundError) as e:
            parser.parse(bad_command_name)

        self.assertEqual(e.exception.cmd_name, "sdfsfdr")

    def test_canParseAnUnknownCommand_withTarget(self):
        parser = CommandParser()

        bad_command_name = "sdfsfdr: target"

        with self.assertRaises(CommandNotFoundError) as e:
            parser.parse(bad_command_name)

        self.assertEqual(e.exception.cmd_name, "sdfsfdr")

    def test_whenParsingACommandWithtooManyColons_raisesError(self):
        parser = CommandParser()

        bad_command_name = "add def: target:"

        with self.assertRaises(BadlyFormattedCommand) as e:
            parser.parse(bad_command_name)

    def test_canParsecommandWithTargetAndOneOption(self):
        parser = CommandParser()

        with patch.object(SearchMethodStrategy, "pick_method_for"):
            cmd = parser.parse("search gram=vb: target")

        self.assertEqual(cmd.options, {"gram": "vb"})
        self.assertEqual(cmd.target, "target")

    def test_canParseCommand_display(self):
        parser = CommandParser()

        command = parser.parse("display: myword")

        self.assertIsInstance(command, DisplayCommand)
        self.assertEqual(command.target, "myword")

    def test_canParseCommand_addDefinition(self):
        parser = CommandParser()

        command = parser.parse("add def: myword")

        self.assertIsInstance(command, AddDefinitionCommand)
        self.assertEqual(command.target, "myword")

    def test_canParseCommand_newBare(self):
        parser = CommandParser()

        command = parser.parse("add: myword")

        self.assertIsInstance(command, NewBareCommand)
        self.assertEqual(command.target, "myword")

    def test_canParseCommand_addIdiom(self):
        parser = CommandParser()

        command = parser.parse("add idiom: myword")

        self.assertIsInstance(command, AddIdiomCommand)
        self.assertEqual(command.target, "myword")

    def test_canParseCommand_addDomain(self):
        parser = CommandParser()

        command = parser.parse("add domain: new-domain-item")

        self.assertIsInstance(command, AddDomainCommand)
        self.assertEqual(command.target, "new-domain-item")

    def test_canParseCommand_addStyle(self):
        parser = CommandParser()

        command = parser.parse("add style: new-style-item")

        self.assertIsInstance(command, AddStyleCommand)
        self.assertEqual(command.target, "new-style-item")

    def test_canParseCommand_addObject(self):
        parser = CommandParser()

        command = parser.parse("add object: new-object")

        self.assertIsInstance(command, AddObjectCommand)
        self.assertEqual(command.target, "new-object")

    def test_canParseCommand_addParent(self):
        parser = CommandParser()

        command = parser.parse("add parent: add-parent")

        self.assertIsInstance(command, AddParentCommand)
        self.assertEqual(command.target, "add-parent")

    def test_canParseCommand_addSubject(self):
        parser = CommandParser()

        command = parser.parse("add subject: subject-name")

        self.assertIsInstance(command, AddSubjectCommand)
        self.assertEqual(command.target, "subject-name")

    def test_canParseCommand_showDomains(self):
        parser = CommandParser()

        command = parser.parse("show domains:")

        self.assertIsInstance(command, ShowDomainsCommand)

    def test_canParseCommand_showStyles(self):
        parser = CommandParser()

        command = parser.parse("show styles:")

        self.assertIsInstance(command, ShowStylesCommand)

    def test_canParseCommand_showObjects(self):
        parser = CommandParser()

        command = parser.parse("show objects:")

        self.assertIsInstance(command, ShowObjectsCommand)

    def test_canParseCommand_showParents(self):
        parser = CommandParser()

        command = parser.parse("show parents:")

        self.assertIsInstance(command, ShowParentCommand)

    def test_canParseCommand_showSubjects(self):
        parser = CommandParser()

        command = parser.parse("show subjects:")

        self.assertIsInstance(command, ShowSubjectsCommand)

    def test_canParseCommand_search(self):
        parser = CommandParser()

        with patch.object(SearchMethodStrategy, "pick_method_for"):
            command = parser.parse("search: myword")

        self.assertIsInstance(command, SearchExplanationCommand)
        self.assertEqual(command.target, "myword")

    def test_canParseCommand_usage(self):
        parser = CommandParser()

        with patch.object(SearchMethodStrategy, "pick_method_for"):
            command = parser.parse("usage: myword")

        self.assertIsInstance(command, UsageCommand)
        self.assertEqual(command.target, "myword")

    def test_canParseCommand_list(self):
        parser = CommandParser()

        command = parser.parse("list:")

        self.assertIsInstance(command, ListCommand)

    def test_canParseCommand_list_withTarget(self):
        parser = CommandParser()

        command = parser.parse("list: myword")

        self.assertIsInstance(command, ListCommand)
        self.assertEqual(command.target, "myword")

    def test_canParseCommand_vim(self):
        parser = CommandParser()

        command = parser.parse("vim: myword")

        self.assertIsInstance(command, VimCommand)
        self.assertEqual(command.target, "myword")

    def test_canParseCommand_renameParent(self):
        parser = CommandParser()

        command = parser.parse("rename parent: parent_old -> parent_new")

        self.assertIsInstance(command, RenameParentCommand)
        self.assertEqual(command.target, "parent_old -> parent_new")

    def test_whenCommandIsNotRecognized_raisesError(self):
        parser = CommandParser()

        with self.assertRaises(CommandNotFoundError) as e:
            parser.parse("<invalid-command>: target")

        self.assertEqual(e.exception.cmd_name, '<invalid-command>')

    def test_whenTargetIsNotGiven_targetPropertyOfAttributeWillBeEmpty(self):
        parser = CommandParser()

        command = parser.parse("print:")

        self.assertEqual(command.target, "")

    def test_whenOptionsAreNotGiven_optionsPropertyOfAttributeWillBeEmpty(self):
        parser = CommandParser()

        command = parser.parse("print:")

        self.assertEqual(command.options, {})


if __name__ == "__main__":
    unittest.main()
