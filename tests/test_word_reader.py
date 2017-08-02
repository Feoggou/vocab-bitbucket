import unittest
from unittest.mock import patch, call, ANY

from src.word_reader import WordReader
from src.group_reader import DefGroupReader
from src.list_reader import ListReader
from src.item_reader import ItemReader
from src.word_info import WordInfo


class WordReaderTest(unittest.TestCase):

    def test_read_word(self):
        reader = WordReader()
        word_info = WordInfo()
        word_info.word = "happy"
        word_info.origin = ""
        word_info.frequency = 4
        word_info.groups = "defgroups"
        word_info.idioms = "idioms"

        with patch.object(DefGroupReader, "read", autospec=True) as mock_read_group:
            mock_read_group.return_value = "defgroups"

            with patch.object(ListReader, "read", autospec=True) as mock_read_list:
                mock_read_list.return_value = "idioms"

                with patch.object(ItemReader, "read", autospec=True) as mock_input:
                    mock_input.side_effect = ["happy", "", 4, []]

                    result = reader.read()

        calls = [call(ANY), call(ANY), call(ANY)]
        mock_input.assert_has_calls(calls)

        mock_read_group.assert_called_once()
        mock_read_list.assert_called_once()
        self.assertEqual(result, word_info)

    def test_readWordAttribute_groups(self):
        reader = WordReader()
        word_info = WordInfo()

        # TODO: consider renaming "groups" -> "definitions"
        with patch.object(ItemReader, "read", autospec=True) as mock_input:
            mock_input.side_effect = [
                ["gvalues"], ["wordforms"], "def", ["ex"], ["categ"], ["applies"], ["similar"], "notes", "usefulness"
            ]
            reader.read_attribute(word_info, "groups")

        calls = [
            call(ANY), call(ANY), call(ANY), call(ANY),
            call(ANY), call(ANY), call(ANY),
            call(ANY),
            call(ANY)
        ]

        mock_input.assert_has_calls(calls)

    def test_readAttribute_idioms(self):
        reader = WordReader()
        word_info = WordInfo()

        with patch.object(ItemReader, "read", autospec=True) as mock_input:
            mock_input.side_effect = [
                "idiom1", "idiom2", ""
            ]
            reader.read_attribute(word_info, "idioms")

        calls = [call(ANY), call(ANY), call(ANY)]

        mock_input.assert_has_calls(calls)


if __name__ == '__main__':
    unittest.main()
