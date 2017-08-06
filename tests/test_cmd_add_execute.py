import unittest
from unittest.mock import patch, MagicMock
from copy import deepcopy

from src.cmd_add import AddCommand


class DeepCopyMock(MagicMock):
    def __call__(self, *args, **kwargs):
        args = deepcopy(args)
        kwargs = deepcopy(kwargs)
        return super(DeepCopyMock, self).__call__(*args, **kwargs)


class ExecuteTest(unittest.TestCase):

    def test_executeAdd_readsDetails_savesJson_returnsJson(self):
        addCmd  = AddCommand()

        details = ("word_info", "def_group", "word_forms", "idiom_group")

        with patch.object(AddCommand, "read_details", autospec=True) as mock_read:
            mock_read.return_value = details

            with patch.object(AddCommand, "save_json", new_callable=DeepCopyMock) as mock_save:
                result = addCmd.execute()

        mock_read.assert_called_once()
        mock_save.assert_called_once_with(details[0], details[1], details[2], details[3])

        self.assertEqual(details, result)


if __name__ == '__main__':
    unittest.main()
