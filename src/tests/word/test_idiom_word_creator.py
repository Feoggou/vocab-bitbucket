import unittest
from unittest.mock import patch

from vocabulary.word.creator import WordIdiomCreator
from vocabulary.word.word import Word

from vocabulary.reader.structure import StructureReader

from vocabulary.groups.word_info import WordInfo
from vocabulary.groups.derived_forms import DerivedForms
from vocabulary.groups.idiom_group import IdiomGroup


class WordIdiomCreatorTest(unittest.TestCase):

    def test_readDetails_calls_wordReaderFor_allGroups_and_returnsTheObjects(self):
        root_word = "<dummy"
        cmd_new = WordIdiomCreator(root_word)

        expected_word = Word(name=root_word, word_info=WordInfo(), derived_forms=DerivedForms(),
                             idiom_groups=[IdiomGroup(idiom="dummy")])

        with patch.object(StructureReader, "read", autospec=True) as mock_word_reader:
            mock_word_reader.side_effect = [
                expected_word.idiom_groups[0], expected_word.word_info, expected_word.derived_forms
            ]

            word = cmd_new._read_details()

        self.assertEqual(word.word_info, expected_word.word_info)
        self.assertEqual(word.derived_forms, expected_word.derived_forms)
        self.assertEqual(word.idiom_groups, expected_word.idiom_groups)


if __name__ == '__main__':
    unittest.main()
