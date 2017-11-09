import unittest
from unittest.mock import patch

from vocabulary.groups.idiom_group import *


class IdiomGroupTest(unittest.TestCase):
    @patch.object(NotEmptyItemReader, "read")
    @patch.object(Definition, "read")
    def test_definition(self, mock_definition, mock_idiom):
        definition = Definition(gram_value="vt")
        expression = "my expression"

        expected_idiom_group = IdiomGroup(expression=expression, **definition.__dict__)

        mock_definition.return_value = definition
        mock_idiom.return_value = expression

        group = IdiomGroup.read()

        self.assertEqual(group, expected_idiom_group)


if __name__ == '__main__':
    unittest.main()
