import unittest
from unittest.mock import patch

from src.cmd_add import AddCommand
from src.word_data import WordData
from src.structure_reader import StructureReader

from tests.deep_copy_mock import DeepCopyMock


class AddCommandTest(unittest.TestCase):

    def test_executeAdd_readsDetails_savesJson_returnsJson(self):
        word_name = "<dummy_word>"
        addCmd = AddCommand(word_name)

        expected_word_data = WordData(root_word=word_name, word_info="word_info", word_forms="word_forms",
                                      def_group="def_group", idiom_group="idiom_group")

        with patch.object(AddCommand, "read_details", autospec=True) as mock_read:
            mock_read.return_value = expected_word_data

            with patch.object(AddCommand, "save_json", new_callable=DeepCopyMock) as mock_save:
                result = addCmd.execute()

        mock_read.assert_called_once()
        mock_save.assert_called_once_with(expected_word_data)

        self.assertEqual(result, expected_word_data)

    def test_readDetails_createsWordData_withRootWord(self):
        expected_root_word = "<dummy>"
        addCmd = AddCommand(expected_root_word)

        with patch.object(AddCommand, "_read_details"):
            with patch.object(StructureReader, "read"):
                word_data = addCmd.read_details()

        self.assertEqual(word_data.root_word, expected_root_word)


if __name__ == '__main__':
    unittest.main()
