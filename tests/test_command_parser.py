import unittest


from src.commands.command_parser import *


class CommandParserTest(unittest.TestCase):
    def test_simple_command(self):
        parser = CommandParser()

        cmd = parser.parse("quit")

        self.assertIsInstance(cmd, QuitCommand)
        self.assertEqual(cmd.options, None)
        self.assertEqual(cmd.what, None)


if __name__ == "__main__":
    unittest.main()
