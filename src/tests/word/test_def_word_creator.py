import unittest
from unittest.mock import patch

from vocabulary.word.word_creator import WordDefCreator
from vocabulary.word.word import Word

from vocabulary.reader.structure_reader import StructureReader

from vocabulary.groups.word_info import WordInfo
from vocabulary.groups.def_group import DefGroup
from vocabulary.groups.derived_forms import DerivedForms


class WordDefCreatorTest(unittest.TestCase):

    def test_readDetails_calls_wordReaderFor_allGroups_and_returnsTheObjects(self):
        root_word = "<dummy>"
        cmd_new = WordDefCreator(root_word)

        expected_word = Word(name=root_word, word_info=WordInfo(), derived_forms=DerivedForms(), def_groups=[DefGroup()])

        with patch.object(StructureReader, "read", autospec=True) as mock_word_reader:
            mock_word_reader.side_effect = [
                expected_word.def_groups[0], expected_word.word_info, expected_word.derived_forms
            ]

            word = cmd_new._read_details()

        self.assertEqual(word.word_info, expected_word.word_info)
        self.assertEqual(word.def_groups, expected_word.def_groups)
        self.assertEqual(word.derived_forms, expected_word.derived_forms)


if __name__ == '__main__':
    unittest.main()
