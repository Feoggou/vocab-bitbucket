import unittest


from vocabulary.parser.command_with_options_parser import *
from vocabulary.utils.errors import *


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
        parser = CommandWithOptionsParser("search gram=vb domain=mydomain")
        parser.parse()

        self.assertEqual(parser.command, "search")
        self.assertEqual(parser.options, {"gram": "vb", "domain": "mydomain"})

    # @unittest.skip("")
    def test_commandWith_threeOptions(self):
        parser = CommandWithOptionsParser("search gram=vb domain=mydomain parent=myparent")
        parser.parse()

        self.assertEqual(parser.command, "search")
        self.assertEqual(parser.options, {"gram": "vb", "domain": "mydomain", "parent": "myparent"})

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
        parser = CommandWithOptionsParser("search domain=\"my domain\"")
        parser.parse()

        self.assertEqual(parser.command, "search")
        self.assertEqual(parser.options, {"domain": "my domain"})

    def test_commandWith_multiwordQuotedOption_manyWhitespaces_inQuotes(self):
        parser = CommandWithOptionsParser("search domain=\"my   domain\"")
        parser.parse()

        self.assertEqual(parser.command, "search")
        self.assertEqual(parser.options, {"domain": "my   domain"})


if __name__ == "__main__":
    unittest.main()
