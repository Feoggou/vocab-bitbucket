import unittest
from unittest.mock import patch, MagicMock
from copy import deepcopy

from src.cmd_add import AddCommand
from src.word_data import WordData


class DeepCopyMock(MagicMock):
    def __call__(self, *args, **kwargs):
        args = deepcopy(args)
        kwargs = deepcopy(kwargs)
        return super(DeepCopyMock, self).__call__(*args, **kwargs)


class ExecuteTest(unittest.TestCase):

    def test_executeAdd_readsDetails_savesJson_returnsJson(self):
        addCmd  = AddCommand()

        expected_word_data = WordData()

        expected_word_data.word_info = "word_info"
        expected_word_data.word_forms = "word_forms"
        expected_word_data.def_group = "def_group"
        expected_word_data.idiom_group = "idiom_group"

        with patch.object(AddCommand, "read_details", autospec=True) as mock_read:
            mock_read.return_value = expected_word_data

            with patch.object(AddCommand, "save_json", new_callable=DeepCopyMock) as mock_save:
                result = addCmd.execute()

        mock_read.assert_called_once()
        mock_save.assert_called_once_with(expected_word_data)

        self.assertEqual(result, expected_word_data)


if __name__ == '__main__':
    unittest.main()
