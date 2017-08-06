import unittest
from unittest.mock import patch, call

from src.cmd_add import AddCommand
from src.structure_reader import StructureReader
from src.word_info import WordInfo
from src.def_group import DefGroup
from src.word_forms import WordForms
from src.idiom_group import IdiomGroup
from src.word_data import WordData


class AddCommandTest(unittest.TestCase):

    def test_readDetails_calls_wordReaderFor_allGroups_and_returnsTheObjects(self):
        cmd_add = AddCommand()

        expected_word_data = WordData()
        expected_word_data.word_info = WordInfo()
        expected_word_data.def_group = DefGroup()
        expected_word_data.forms = WordForms()
        expected_word_data.idiom_group = IdiomGroup()

        with patch.object(StructureReader, "read", autospec=True) as mock_word_reader:
            mock_word_reader.side_effect = [
                expected_word_data.word_info, expected_word_data.def_group, expected_word_data.forms,
                expected_word_data.idiom_group
            ]

            word_data = cmd_add.read_details()

        self.assertEqual(word_data.word_info, expected_word_data.word_info)
        self.assertEqual(word_data.def_group, expected_word_data.def_group)
        self.assertEqual(word_data.word_forms, expected_word_data.forms)
        self.assertEqual(word_data.idiom_group, expected_word_data.idiom_group)


if __name__ == '__main__':
    unittest.main()
