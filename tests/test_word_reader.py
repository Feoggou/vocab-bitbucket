import unittest
from unittest.mock import patch, call

from src.word_reader import WordReader
from src.word_info import WordInfo


class WordReaderTest(unittest.TestCase):

    def test_read_word(self):
        reader = WordReader()
        word_info = WordInfo()
        word_info.word = "happy"
        word_info.origin = ""
        word_info.frequency = 4
        word_info.groups = []
        word_info.idioms = []

        with patch.object(reader, "read_input") as mock_input:
            mock_input.side_effect = ["happy", "", 4, [], []]

            result = reader.read()

        calls = [
            call("Word name: "), call("Origin: "), call("Frequency: "), call("Adding definition group... "),
            call("Adding idioms... ")
        ]

        mock_input.assert_has_calls(calls)
        self.assertEqual(result, word_info)


if __name__ == '__main__':
    unittest.main()
