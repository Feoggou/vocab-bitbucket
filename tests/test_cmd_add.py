import unittest
from unittest.mock import patch

from src.cmd_add import AddCommand
from src.structure_reader import StructureReader
from src.word_info import WordInfo


class AddCommandTest(unittest.TestCase):

    def test_readDetails_calls_wordReader(self):
        cmd_add = AddCommand()
        word_info = WordInfo()

        with patch.object(StructureReader, "read") as mock_word_reader:
            mock_word_reader.return_value = word_info

            result = cmd_add.read_details()

        mock_word_reader.assert_called_once()
        self.assertEqual(word_info, result)


if __name__ == '__main__':
    unittest.main()
