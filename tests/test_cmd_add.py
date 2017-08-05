import unittest
from unittest.mock import patch, call

from src.cmd_add import AddCommand
from src.structure_reader import StructureReader
from src.word_info import WordInfo
from src.def_group import DefGroup


class AddCommandTest(unittest.TestCase):
    def test_readDetails_calls_wordReader(self):
        cmd_add = AddCommand()
        word_info = WordInfo()

        with patch.object(StructureReader, "read") as mock_word_reader:
            mock_word_reader.return_value = word_info

            # NOTE: result is a tuple. Will test only result[0] = WordInfo
            result = cmd_add.read_details()

        mock_word_reader.assert_has_calls([call(), call()])
        self.assertEqual(word_info, result[0])

    def test_readDetails_calls_wordReaderForDefGroup_returnsJson(self):
        cmd_add = AddCommand()

        with patch.object(StructureReader, "read") as mock_word_reader:
            mock_word_reader.side_effect = [WordInfo(), DefGroup()]

            word_info, def_group = cmd_add.read_details()

        mock_word_reader.assert_has_calls([call(), call()])
        self.assertIsInstance(word_info, WordInfo)
        self.assertIsInstance(def_group, DefGroup)


if __name__ == '__main__':
    unittest.main()
