import unittest
from unittest.mock import patch

from vocabulary.domain.entries.idiom import *


class IdiomTest(unittest.TestCase):
    @patch.object(NotEmptyItemReader, "read")
    @patch.object(Definition, "read")
    def test_definition(self, mock_definition, mock_idiom):
        definition = Definition(gram_value="vt")
        expression = "my expression"

        expected_idiom = Idiom(expression=expression, **definition.__dict__)

        mock_definition.return_value = definition
        mock_idiom.return_value = expression

        idiom = Idiom.read()

        self.assertEqual(idiom, expected_idiom)


if __name__ == '__main__':
    unittest.main()
