import unittest
from unittest.mock import patch, call

from src.cmd_add import AddCommand
from src.structure_reader import StructureReader
from src.word_info import WordInfo
from src.def_group import DefGroup
from src.word_forms import WordForms
from src.idiom_group import IdiomGroup


class AddCommandTest(unittest.TestCase):

    def test_readDetails_calls_wordReaderFor_allGroups_and_returnsTheObjects(self):
        cmd_add = AddCommand()

        expected_word_info = WordInfo()
        expected_def_group = DefGroup()
        expected_forms = WordForms()
        expected_idioms = IdiomGroup()

        with patch.object(StructureReader, "read", autospec=True) as mock_word_reader:
            mock_word_reader.side_effect = [expected_word_info, expected_def_group, expected_forms, expected_idioms]

            word_info, def_group, word_forms, idioms = cmd_add.read_details()

        self.assertEqual(word_info, expected_word_info)
        self.assertEqual(def_group, expected_def_group)
        self.assertEqual(word_forms, expected_forms)
        self.assertEqual(idioms, expected_idioms)


if __name__ == '__main__':
    unittest.main()
