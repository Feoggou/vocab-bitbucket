import unittest
from unittest.mock import patch

from src.word_saver import WordSaver
from src.word import Word


class WordSaverTest(unittest.TestCase):
    def test_save_extractsJsons_savesFile(self):
        word_saver = WordSaver()
        word = Word(root_word="myword")

        json_object = "<dummy>"

        with patch.object(WordSaver, "extract_json", autospec=True) as mock_extract:
            mock_extract.return_value = json_object
            with patch.object(WordSaver, "save_file", autospec=True) as mock_save_file:
                word_saver.save(word)

        mock_extract.assert_called_once_with(word_saver, word)
        mock_save_file.assert_called_once_with(word_saver, json_object)


if __name__ == "__main__":
    unittest.main()
