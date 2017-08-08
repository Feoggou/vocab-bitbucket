import unittest
from unittest.mock import patch

from src.word_saver import WordSaver
from src.json_extractor import WordExtractor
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

    def test_extract_json(self):
        word_saver = WordSaver()
        word = Word(root_word="myword")

        expected_json_object = "<dummy_json_object>"

        with patch.object(WordExtractor, "extract_info") as mock_info:
            mock_info.return_value = "<dummy_info>"

            with patch.object(WordExtractor, "extract_forms") as mock_forms:
                mock_forms.return_value = "<dummy_forms>"

                with patch.object(WordExtractor, "extract_def_groups") as mock_def_groups:
                    mock_def_groups.return_value = "<dummy_defs>"

                    with patch.object(WordExtractor, "extract_idiom_groups") as mock_idiom_groups:
                        mock_idiom_groups.return_value = "<dummy_idioms>"

                        with patch.object(WordExtractor, "fetch_result") as mock_result:
                            mock_result.return_value = expected_json_object

                            json_object = word_saver.extract_json(word)

        mock_info.assert_called_once_with(word)
        mock_forms.assert_called_once_with(word)
        mock_def_groups.assert_called_once_with(word)
        mock_idiom_groups.assert_called_once_with(word)

        self.assertEqual(json_object, expected_json_object)


if __name__ == "__main__":
    unittest.main()
