import unittest


from src.commands.command_parser import *
from src.errors import *


class CommandWithOptionsParserTest(unittest.TestCase):
    def test_commandWith_noOption(self):
        parser = CommandWithOptionsParser("search")
        parser.parse()

        self.assertEqual(parser.command, "search")
        self.assertEqual(parser.options, None)

    def test_commandWith_oneOption(self):
        parser = CommandWithOptionsParser("search gram=vb")
        parser.parse()

        self.assertEqual(parser.command, "search")
        self.assertEqual(parser.options, {"gram": "vb"})

    def test_commandWith_twoOptions(self):
        parser = CommandWithOptionsParser("search gram=vb categ=mycateg")
        parser.parse()

        self.assertEqual(parser.command, "search")
        self.assertEqual(parser.options, {"gram": "vb", "categ": "mycateg"})

    def test_commandWith_threeOptions(self):
        parser = CommandWithOptionsParser("search gram=vb categ=mycateg similar=mysim")
        parser.parse()

        self.assertEqual(parser.command, "search")
        self.assertEqual(parser.options, {"gram": "vb", "categ": "mycateg", "similar": "mysim"})

    def test_command_optionWithoutValue_raisesError(self):
        parser = CommandWithOptionsParser("search gram=")

        with self.assertRaises(BadlyFormattedCommand):
            parser.parse()

        self.assertEqual(parser.command, "search")

    def test_command_optionWithoutKey_raisesException(self):
        parser = CommandWithOptionsParser("search =vb")

        with self.assertRaises(BadlyFormattedCommand):
            parser.parse()

        self.assertEqual(parser.command, "search")

    def test_command_withSubcommand(self):
        parser = CommandWithOptionsParser("add def")
        parser.parse()

        self.assertEqual(parser.command, "add def")
        self.assertEqual(parser.options, None)

    def test_commandWithEqual_raisesError(self):
        parser = CommandWithOptionsParser("option=value")

        with self.assertRaises(BadlyFormattedCommand):
            parser.parse()

    # options with quotes
    # command like "search=yes" should be interpreted as cmd name = "search=yes"


if __name__ == "__main__":
    unittest.main()
