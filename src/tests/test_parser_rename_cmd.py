import unittest

from vocabulary.commands.rename_parser import RenameCommandParser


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


if __name__ == '__main__':
    unittest.main()
