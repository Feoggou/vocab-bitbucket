from vocabulary.word.word import Word
from vocabulary.word.file import WordFile

import unittest
from unittest.mock import patch


class WordTest(unittest.TestCase):
    def test_save(self):
        word_name = "myword"
        word = Word(root_word=word_name)

        json_object = "<dummy>"

        with patch.object(Word, "_to_json") as mock_to_json:
            mock_to_json.return_value = json_object
            with patch.object(Word, "_save_json") as mock_save_json:
                word.save()

        mock_to_json.assert_called_once()
        mock_save_json.assert_called_once_with(json_object)

    @patch.object(Word, "_from_json")
    @patch.object(WordFile, "read")
    def test_loadWord(self, mock_read, mock_from_json):
        expected_word = Word(root_word="<root>")
        mock_read.return_value = {"json": "word"}
        mock_from_json.return_value = expected_word

        result = Word.load("<word-name>")

        self.assertIs(result, expected_word)


if __name__ == "__main__":
    unittest.main()
