import unittest
from unittest.mock import patch

from vocabulary.word.saver import WordSaver
from vocabulary.word.word import Word


class WordSaverTest(unittest.TestCase):
    def test_save_extractsJsons_savesFile(self):
        word_saver = WordSaver()
        word_name = "myword"
        word = Word(name=word_name)

        json_object = "<dummy>"

        with patch.object(Word, "to_json") as mock_extract:
            mock_extract.return_value = json_object
            with patch.object(WordSaver, "_save_file") as mock_save_file:
                word_saver.save(word)

        mock_extract.assert_called_once_with()
        mock_save_file.assert_called_once_with(word_name, json_object)


if __name__ == "__main__":
    unittest.main()
