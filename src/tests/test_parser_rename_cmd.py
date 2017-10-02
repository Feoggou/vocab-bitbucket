import unittest

from vocabulary.commands.rename_parser import RenameCommandParser
from vocabulary.errors import *


class RenameCommandParserTest(unittest.TestCase):
    def test_parse_simple(self):
        parser = RenameCommandParser()

        old, new = parser.parse_expression("old_name -> new_name")

        self.assertEqual(old, "old_name")
        self.assertEqual(new, "new_name")

    def test_parse_withNoSpaces(self):
        parser = RenameCommandParser()

        old, new = parser.parse_expression("old_name->new_name")

        self.assertEqual(old, "old_name")
        self.assertEqual(new, "new_name")

    def test_parse_withQuotesAndSpaces(self):
        parser = RenameCommandParser()

        old, new = parser.parse_expression('"old name" -> "new name"')

        self.assertEqual(old, "old name")
        self.assertEqual(new, "new name")

    def test_parse_badlyFormat_noArrow(self):
        parser = RenameCommandParser()

        with self.assertRaises(BadlyFormattedCommand):
            parser.parse_expression("no arrow here")

    def test_parse_badlyFormat_tooManyArrows(self):
        parser = RenameCommandParser()

        with self.assertRaises(BadlyFormattedCommand):
            parser.parse_expression("a -> b -> c")


if __name__ == '__main__':
    unittest.main()
