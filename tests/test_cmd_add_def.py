import unittest
from unittest.mock import patch

from src.cmd_add_def import AddDefCommand
from src.structure_reader import StructureReader
from src.word_info import WordInfo
from src.def_group import DefGroup
from src.word_forms import WordForms
from src.word_data import Word


class AddCommandTest(unittest.TestCase):

    def test_readDetails_calls_wordReaderFor_allGroups_and_returnsTheObjects(self):
        root_word = "<dummy>"
        cmd_add = AddDefCommand(root_word)

        expected_word = Word(root_word=root_word, word_info=WordInfo(), word_forms=WordForms(),
                                  def_group=DefGroup())

        with patch.object(StructureReader, "read", autospec=True) as mock_word_reader:
            mock_word_reader.side_effect = [
                expected_word.word_info, expected_word.def_group, expected_word.word_forms
            ]

            word = cmd_add.read_details()

        self.assertEqual(word.word_info, expected_word.word_info)
        self.assertEqual(word.def_group, expected_word.def_group)
        self.assertEqual(word.word_forms, expected_word.word_forms)


if __name__ == '__main__':
    unittest.main()
