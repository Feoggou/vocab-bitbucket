import unittest
from unittest.mock import patch

from src.commands.cmd_new_idiom import WordIdiomCreator
from src.reader.structure_reader import StructureReader
from src.groups.word_info import WordInfo
from src.groups.word_forms import WordForms
from src.groups.idiom_group import IdiomGroup
from src.word import Word


class WordIdiomCreatorTest(unittest.TestCase):

    def test_readDetails_calls_wordReaderFor_allGroups_and_returnsTheObjects(self):
        root_word = "<dummy"
        cmd_new = WordIdiomCreator(root_word)

        expected_word = Word(root_word=root_word, word_info=WordInfo(), word_forms=WordForms(),
                             idiom_groups=[IdiomGroup()])

        with patch.object(StructureReader, "read", autospec=True) as mock_word_reader:
            mock_word_reader.side_effect = [
                expected_word.word_info, expected_word.idiom_groups[0], expected_word.word_forms
            ]

            word = cmd_new.read_details()

        self.assertEqual(word.word_info, expected_word.word_info)
        self.assertEqual(word.word_forms, expected_word.word_forms)
        self.assertEqual(word.idiom_groups, expected_word.idiom_groups)


if __name__ == '__main__':
    unittest.main()
