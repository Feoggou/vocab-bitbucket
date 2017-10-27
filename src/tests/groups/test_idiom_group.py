import unittest
from unittest.mock import patch

from vocabulary.groups.idiom_group import *


class IdiomGroupTest(unittest.TestCase):
    @patch.object(NotEmptyItemReader, "read")
    @patch.object(DefGroup, "read")
    def test_defgroup(self, mock_def_group, mock_idiom):
        def_group = DefGroup(gram_value="vt")
        idiom_name = "my idiom"

        expected_idiom_group = IdiomGroup(idiom=idiom_name, **def_group.__dict__)

        mock_def_group.return_value = def_group
        mock_idiom.return_value = idiom_name

        group = IdiomGroup.read()

        self.assertEqual(group, expected_idiom_group)


if __name__ == '__main__':
    unittest.main()
