import unittest
from unittest.mock import patch

from vocabulary import utilities
from vocabulary import config


class UtilitiesTest(unittest.TestCase):
    def test_getVocabWords_returnsWordsOrdered(self):
        with patch("os.listdir") as mock_list:
            mock_list.return_value = ["myword2.word", "myword3.word", "myword1.word"]

            found_files = utilities.get_vocab_words()

        mock_list.assert_called_once_with(config.OUTPUT_JSON_DIR)
        self.assertEqual(found_files, ["myword1", "myword2", "myword3"])

    def test_getVocabWords_returnsWords_onlyForVocabFiles(self):
        with patch("os.listdir") as mock_list:
            mock_list.return_value = ["a.word", "b.txt", ".files", "c.word"]

            found_files = utilities.get_vocab_words()

        mock_list.assert_called_once_with(config.OUTPUT_JSON_DIR)
        self.assertEqual(found_files, ["a", "c"])


if __name__ == "__main__":
    unittest.main()
