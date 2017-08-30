import unittest


from src.commands.command_parser import *
from src.errors import *


class CommandWithOptionsParserTest(unittest.TestCase):
    # @unittest.skip("")
    def test_commandWith_noOption(self):
        parser = CommandWithOptionsParser("search")
        parser.parse()

        self.assertEqual(parser.command, "search")
        self.assertEqual(parser.options, None)

    # @unittest.skip("")
    def test_commandWith_oneOption(self):
        parser = CommandWithOptionsParser("search gram=vb")
        parser.parse()

        self.assertEqual(parser.command, "search")
        self.assertEqual(parser.options, {"gram": "vb"})

    # @unittest.skip("")
    def test_commandWith_twoOptions(self):
        parser = CommandWithOptionsParser("search gram=vb categ=mycateg")
        parser.parse()

        self.assertEqual(parser.command, "search")
        self.assertEqual(parser.options, {"gram": "vb", "categ": "mycateg"})

    # @unittest.skip("")
    def test_commandWith_threeOptions(self):
        parser = CommandWithOptionsParser("search gram=vb categ=mycateg similar=mysim")
        parser.parse()

        self.assertEqual(parser.command, "search")
        self.assertEqual(parser.options, {"gram": "vb", "categ": "mycateg", "similar": "mysim"})

    # @unittest.skip("")
    def test_command_optionWithoutValue_raisesError(self):
        parser = CommandWithOptionsParser("search gram=")

        with self.assertRaises(BadlyFormattedCommand):
            parser.parse()

        self.assertEqual(parser.command, "search")

    # @unittest.skip("")
    def test_command_optionWithoutKey_raisesException(self):
        parser = CommandWithOptionsParser("search =vb")

        with self.assertRaises(BadlyFormattedCommand):
            parser.parse()

        self.assertEqual(parser.command, "search")

    # @unittest.skip("")
    def test_command_withSubcommand(self):
        parser = CommandWithOptionsParser("add def")
        parser.parse()

        self.assertEqual(parser.command, "add def")
        self.assertEqual(parser.options, None)

    # @unittest.skip("")
    def test_commandWithEqual_raisesError(self):
        parser = CommandWithOptionsParser("option=value")

        with self.assertRaises(BadlyFormattedCommand):
            parser.parse()

    # @unittest.skip("")
    def test_commandWith_oneQuotedOption(self):
        parser = CommandWithOptionsParser("search gram=\"vb\"")
        parser.parse()

        self.assertEqual(parser.command, "search")
        self.assertEqual(parser.options, {"gram": "vb"})

    # @unittest.skip("")
    def test_commandWith_oneMultiwordQuotedOption(self):
        parser = CommandWithOptionsParser("search categ=\"my categ\"")
        parser.parse()

        self.assertEqual(parser.command, "search")
        self.assertEqual(parser.options, {"categ": "my categ"})

    # too many spaces, e.g. 'categ="my   categ"'
    #                       'categ = "my categ"'
    #                       ' categ  =  "my categ"'
    #                       'categ = " my categ "  similar = " my similar "'
    #                       'categ="my categ' --- quote not ended
    #                       'categ="my categ similar=my similar"'
    #                       'categ="my categ similar="my similar'


if __name__ == "__main__":
    unittest.main()
