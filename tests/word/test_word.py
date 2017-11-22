from vocabulary.word.word import Word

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


if __name__ == "__main__":
    unittest.main()
