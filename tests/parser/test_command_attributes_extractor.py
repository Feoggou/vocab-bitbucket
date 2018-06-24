import unittest


from vocabulary.parser.command_attributes_extractor import CommandAttributesExtractor
from vocabulary.utils.errors import *


class CommandAttributesExtractorTest(unittest.TestCase):
    def test_canExtractAttributesOfCommand_withNoOption(self):
        parser = CommandAttributesExtractor("search")

        parser.parse()

        self.assertEqual(parser.command, "search")
        self.assertEqual(parser.options, {})

    def test_canExtractAttributesOfCommand_withOneOption(self):
        parser = CommandAttributesExtractor("search gram=vb")

        parser.parse()

        self.assertEqual(parser.command, "search")
        self.assertEqual(parser.options, {"gram": "vb"})

    def test_canExtractAttributesOfCommand_withTwoOptions(self):
        parser = CommandAttributesExtractor("search gram=vb domain=mydomain")

        parser.parse()

        self.assertEqual(parser.command, "search")
        self.assertEqual(parser.options, {"gram": "vb", "domain": "mydomain"})

    def test_canExtractAttributesOfCommand_withThreeOptions(self):
        parser = CommandAttributesExtractor("search gram=vb domain=mydomain parent=myparent")

        parser.parse()

        self.assertEqual(parser.command, "search")
        self.assertEqual(parser.options, {"gram": "vb", "domain": "mydomain", "parent": "myparent"})

    def test_whenExtractingAttributesOfCommand_withOptionWithoutValue_raisesError(self):
        parser = CommandAttributesExtractor("search gram=")

        with self.assertRaises(BadlyFormattedCommand):
            parser.parse()

    def test_whenExtractingAttributesOfCommand_withOptionWithoutKey_raisesError(self):
        parser = CommandAttributesExtractor("search =vb")

        with self.assertRaises(BadlyFormattedCommand):
            parser.parse()

    def test_canExtractFullCommandName_whenCommandHasMultipleWords(self):
        parser = CommandAttributesExtractor("add def")

        parser.parse()

        self.assertEqual(parser.command, "add def")
        self.assertEqual(parser.options, {})

    def test_whenCommandNameIsMissing_raisesError(self):
        parser = CommandAttributesExtractor("option=value")

        with self.assertRaises(BadlyFormattedCommand):
            parser.parse()

    # TODO: An OptionParser?
    def test_canExtractOptionValue_whenItsQuoted(self):
        parser = CommandAttributesExtractor("search gram=\"vb\"")

        parser.parse()

        self.assertEqual(parser.command, "search")
        self.assertEqual(parser.options, {"gram": "vb"})

    def test_canExtractOptionValueInMultiword_whenItsQuoted(self):
        parser = CommandAttributesExtractor("search domain=\"my domain\"")
        parser.parse()

        self.assertEqual(parser.command, "search")
        self.assertEqual(parser.options, {"domain": "my domain"})

    def test_whenExtractionOptionValueInMultiwordQuoted_whitespacesArePreserved(self):
        parser = CommandAttributesExtractor("search domain=\"my   domain\"")

        parser.parse()

        self.assertEqual(parser.command, "search")
        self.assertEqual(parser.options, {"domain": "my   domain"})


if __name__ == "__main__":
    unittest.main()
