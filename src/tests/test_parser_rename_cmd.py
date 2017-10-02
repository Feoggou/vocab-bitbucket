import unittest

from vocabulary.commands.rename_parser import RenameCommandParser


class RenameCommandParserTest(unittest.TestCase):
    def test_parse_simple(self):
        parser = RenameCommandParser()

        old, new = parser.parse_expression("old_name -> new_name")

        self.assertEqual(old, "old_name")
        self.assertEqual(new, "new_name")


if __name__ == '__main__':
    unittest.main()
