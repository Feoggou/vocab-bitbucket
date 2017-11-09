import unittest
from unittest.mock import patch

from vocabulary.word.creator import WordIdiomCreator
from vocabulary.word.word import Word

from vocabulary.groups.word_info import WordInfo
from vocabulary.groups.derived_forms import DerivedForms
from vocabulary.groups.idiom_group import IdiomGroup

from vocabulary.utilities import Printer


class WordIdiomCreatorTest(unittest.TestCase):
    @patch.object(IdiomGroup, "read")
    @patch.object(WordInfo, "read")
    @patch.object(DerivedForms, "read")
    def test_readDetails_calls_wordReaderFor_allGroups_and_returnsTheObjects(self,
                                                                             mock_derived_forms,
                                                                             mock_word_info,
                                                                             mock_idiomgroup_reader):
        root_word = "<dummy"
        cmd_new = WordIdiomCreator(root_word)

        expected_word = Word(name=root_word, word_info=WordInfo(), derived_forms=DerivedForms(),
                             idiom_groups=[IdiomGroup(expression="dummy")])

        mock_idiomgroup_reader.return_value = expected_word.idiom_groups[0]
        mock_word_info.return_value = expected_word.word_info
        mock_derived_forms.return_value = expected_word.derived_forms

        with patch.object(Printer, "output_message"):
            word = cmd_new._read_details()

        self.assertEqual(word.word_info, expected_word.word_info)
        self.assertEqual(word.derived_forms, expected_word.derived_forms)
        self.assertEqual(word.idiom_groups, expected_word.idiom_groups)


if __name__ == '__main__':
    unittest.main()
