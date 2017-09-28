import unittest
from unittest.mock import patch

from vocabulary.word.word_creator import WordCreator
from vocabulary.word.word import Word

from vocabulary.groups.word_info import WordInfo
from vocabulary.groups.derived_forms import DerivedForms
from vocabulary.reader.structure_reader import StructureReader

from tests.deep_copy_mock import DeepCopyMock


class WordCreatorTest(unittest.TestCase):

    def test_execute_readsDetails_savesJson_returnsJson(self):
        word_name = "<dummy_word>"
        newCmd = WordCreator(word_name)

        expected_word = Word(name=word_name, word_info=WordInfo(), derived_forms=DerivedForms(),
                             def_groups=["def_group"], idiom_groups=["idiom_group"])

        with patch.object(WordCreator, "_read_details", autospec=True) as mock_read:
            mock_read.return_value = expected_word

            with patch.object(WordCreator, "_save_json", new_callable=DeepCopyMock) as mock_save:
                result = newCmd.execute()

        mock_read.assert_called_once()
        mock_save.assert_called_once_with(expected_word)

        self.assertEqual(result, expected_word)

    def test_readDetails_createsWordData_withRootWord(self):
        expected_root_word = "<dummy>"
        newCmd = WordCreator(expected_root_word)

        with patch.object(WordCreator, "_read_specific_details"):
            with patch.object(StructureReader, "read"):
                word = newCmd._read_details()

        self.assertEqual(word.word_name, expected_root_word)


if __name__ == '__main__':
    unittest.main()
