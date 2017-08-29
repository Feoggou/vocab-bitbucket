import unittest


from src.commands.command_parser import *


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

    def test_simpleCommand_withColumn(self):
        parser = CommandParser()

        cmd = parser.parse("quit:")

        self.assertIsInstance(cmd, QuitCommand)
        self.assertEqual(cmd.options, None)
        self.assertEqual(cmd.object, "")

    def test_command_withObject(self):
        parser = CommandParser()

        cmd = parser.parse("add def: object")

        self.assertIsInstance(cmd, AddDefCommand)
        self.assertEqual(cmd.options, None)
        self.assertEqual(cmd.object, "object")


if __name__ == "__main__":
    unittest.main()
