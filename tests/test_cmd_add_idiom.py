import unittest
from unittest.mock import patch

from src.cmd_add_idiom import AddIdiomCommand
from src.structure_reader import StructureReader
from src.word_info import WordInfo
from src.word_forms import WordForms
from src.idiom_group import IdiomGroup
from src.word_data import WordData


class AddCommandTest(unittest.TestCase):

    def test_readDetails_calls_wordReaderFor_allGroups_and_returnsTheObjects(self):
        root_word = "<dummy"
        cmd_add = AddIdiomCommand(root_word)

        expected_word_data = WordData(root_word=root_word, word_info=WordInfo(), word_forms=WordForms(),
                                      idiom_group=IdiomGroup())

        with patch.object(StructureReader, "read", autospec=True) as mock_word_reader:
            mock_word_reader.side_effect = [
                expected_word_data.word_info, expected_word_data.idiom_group, expected_word_data.word_forms
            ]

            word_data = cmd_add.read_details()

        self.assertEqual(word_data.word_info, expected_word_data.word_info)
        self.assertEqual(word_data.word_forms, expected_word_data.word_forms)
        self.assertEqual(word_data.idiom_group, expected_word_data.idiom_group)


if __name__ == '__main__':
    unittest.main()
