import unittest
from unittest.mock import patch, call

from src.cmd_add import AddCommand
from src.structure_reader import StructureReader
from src.word_info import WordInfo
from src.def_group import DefGroup


class AddCommandTest(unittest.TestCase):

    def test_readDetails_calls_wordReaderForDefGroupAlso_returnsTheObjects(self):
        cmd_add = AddCommand()

        expected_word_info = WordInfo()
        expected_def_group = DefGroup()

        with patch.object(StructureReader, "read") as mock_word_reader:
            mock_word_reader.side_effect = [expected_word_info, expected_def_group]

            word_info, def_group = cmd_add.read_details()

        mock_word_reader.assert_has_calls([call(), call()])
        self.assertEqual(word_info, expected_word_info)
        self.assertEqual(def_group, expected_def_group)


if __name__ == '__main__':
    unittest.main()
