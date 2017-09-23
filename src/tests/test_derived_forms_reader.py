import unittest
from unittest.mock import patch

from vocabulary.reader.structure_reader import StructureReader
from vocabulary.reader.line_list_reader import LineListReader
from vocabulary.groups.derived_forms import DerivedForms


class DerivedFormsReaderTest(unittest.TestCase):

    @patch.object(LineListReader, "read", autospec=True)
    def test_readAttribute_defGroup(self, mock_list):
        mock_list.side_effect = [
            ["eater"], ["eatable"], ["eat", "eats", "eating", "ate", "eaten"], ["<dummy>"],
            ["boo"]
        ]

        reader = StructureReader(DerivedForms, "Word Forms")
        expected_word_forms = DerivedForms(noun=["eater"], adj=["eatable"], verb=["eat", "eats", "eating", "ate", "eaten"],
                                           adv=["<dummy>"], others=["boo"])

        with patch.object(StructureReader, "print_msg"):
            group = reader.read()

        self.assertEqual(group, expected_word_forms,
                         "\nactual={}\nexpected={}\n\n".format(str(group), str(expected_word_forms)))


if __name__ == '__main__':
    unittest.main()
