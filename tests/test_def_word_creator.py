import unittest
from unittest.mock import patch

from src.commands.cmd_new_def import WordDefCreator
from src.reader.structure_reader import StructureReader
from src.groups.word_info import WordInfo
from src.groups.def_group import DefGroup
from src.groups.word_forms import WordForms
from src.word import Word


class WordDefCreatorTest(unittest.TestCase):

    def test_readDetails_calls_wordReaderFor_allGroups_and_returnsTheObjects(self):
        root_word = "<dummy>"
        cmd_new = WordDefCreator(root_word)

        expected_word = Word(root_word=root_word, word_info=WordInfo(), word_forms=WordForms(), def_groups=[DefGroup()])

        with patch.object(StructureReader, "read", autospec=True) as mock_word_reader:
            mock_word_reader.side_effect = [
                expected_word.word_info, expected_word.def_groups[0], expected_word.word_forms
            ]

            word = cmd_new.read_details()

        self.assertEqual(word.word_info, expected_word.word_info)
        self.assertEqual(word.def_groups, expected_word.def_groups)
        self.assertEqual(word.word_forms, expected_word.word_forms)


if __name__ == '__main__':
    unittest.main()
