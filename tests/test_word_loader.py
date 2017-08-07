import unittest
from unittest.mock import patch

from src.word_loader import WordLoader
from src.word import Word


class WordLoaderTest(unittest.TestCase):
    # must: find file, read json, create Word, load word_info (metadata?), load def_groups, load forms,
    #       load idiom_groups, return word
    #   TODO: Should rename "Word" -> "Word" and WordInfo -> WordMetadata
    def test_load_readsFile_buildsWord_returnsWord(self):
        word_name = "myword"
        loaded_json = {"root_word": word_name, "def_groups": ["<def_group>"]}

        expected_word = Word(root_word=word_name, def_group="<def_group>")
        word_loader = WordLoader()

        with patch.object(word_loader, "read_file", autospec=True) as mock_read:
            mock_read.return_value = loaded_json
            with patch.object(word_loader, "build", autospec=True) as mock_build:
                mock_build.return_value = expected_word

                word = word_loader.load(word_name)

        mock_read.assert_called_once_with(word_name)
        mock_build.assert_called_once_with(loaded_json)

        self.assertEqual(word, expected_word)


if __name__ == "__main__":
    unittest.main()
