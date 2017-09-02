import unittest
from unittest.mock import patch


from vocabulary.commands.command_parser import *
from vocabulary.errors import *
from vocabulary.search_method_strategy import SearchMethodStrategy


class CommandParserTest(unittest.TestCase):
    def test_simpleCommand_quit(self):
        parser = CommandParser()

        cmd = parser.parse("quit")

        self.assertIsInstance(cmd, QuitCommand)
        self.assertEqual(cmd.options, None)
        self.assertEqual(cmd.object, "")

    def test_simpleCommand_help(self):
        parser = CommandParser()

        cmd = parser.parse("help")

        self.assertIsInstance(cmd, HelpCommand)
        self.assertEqual(cmd.options, None)
        self.assertEqual(cmd.object, "")

    def test_simpleCommand_withColon(self):
        parser = CommandParser()

        cmd = parser.parse("quit:")

        self.assertIsInstance(cmd, QuitCommand)
        self.assertEqual(cmd.options, None)
        self.assertEqual(cmd.object, "")

    def test_command_withObject(self):
        parser = CommandParser()

        cmd = parser.parse("add: object")

        self.assertIsInstance(cmd, NewBareCommand)
        self.assertEqual(cmd.options, None)
        self.assertEqual(cmd.object, "object")

    def test_UnknownCommand_simple(self):
        parser = CommandParser()

        bad_command_name = "sdfsfdr"

        with self.assertRaises(CommandNotFoundError) as e:
            parser.parse(bad_command_name)

        self.assertEqual(e.exception.cmd_name, "sdfsfdr")

    def test_UnknownCommand_withObject(self):
        parser = CommandParser()

        bad_command_name = "sdfsfdr: object"

        with self.assertRaises(CommandNotFoundError) as e:
            parser.parse(bad_command_name)

        self.assertEqual(e.exception.cmd_name, "sdfsfdr")

    def test_badlyFormattedCommand_tooManyColons(self):
        parser = CommandParser()

        bad_command_name = "add def: object:"

        with self.assertRaises(BadlyFormattedCommand) as e:
            parser.parse(bad_command_name)

    def test_commandWithObject_1option(self):
        parser = CommandParser()

        with patch.object(SearchMethodStrategy, "pick_method_for"):
            cmd = parser.parse("search gram=vb: object")

        self.assertIsInstance(cmd, SearchDefinitionCommand)
        self.assertEqual(cmd.options, {"gram": "vb"})
        self.assertEqual(cmd.object, "object")


if __name__ == "__main__":
    unittest.main()
