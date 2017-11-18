import unittest
from unittest.mock import patch

from vocabulary.word.saver import WordSaver
from vocabulary.word.word import Word

from vocabulary.json_extractor import JsonExtractor


class WordSaverTest(unittest.TestCase):
    def test_save_extractsJsons_savesFile(self):
        word_saver = WordSaver()
        word_name = "myword"
        word = Word(name=word_name)

        json_object = "<dummy>"

        with patch.object(WordSaver, "_extract_json") as mock_extract:
            mock_extract.return_value = json_object
            with patch.object(WordSaver, "_save_file") as mock_save_file:
                word_saver.save(word)

        mock_extract.assert_called_once_with(word)
        mock_save_file.assert_called_once_with(word_name, json_object)

    def test_extract_json(self):
        word_saver = WordSaver()
        word = Word(name="myword")

        expected_json_object = "<dummy_json_object>"

        with patch.object(JsonExtractor, "extract_metadata") as mock_metadata:
            mock_metadata.return_value = "<dummy_metadata>"

            with patch.object(JsonExtractor, "extract_forms") as mock_forms:
                mock_forms.return_value = "<dummy_forms>"

                with patch.object(JsonExtractor, "extract_definitions") as mock_definitions:
                    mock_definitions.return_value = "<dummy_definitions>"

                    with patch.object(JsonExtractor, "extract_idioms") as mock_idioms:
                        mock_idioms.return_value = "<dummy_idioms>"

                        with patch.object(JsonExtractor, "fetch_result") as mock_result:
                            mock_result.return_value = expected_json_object

                            json_object = word_saver._extract_json(word)

        mock_metadata.assert_called_once()
        mock_forms.assert_called_once()
        mock_definitions.assert_called_once()
        mock_idioms.assert_called_once()

        self.assertEqual(json_object, expected_json_object)


if __name__ == "__main__":
    unittest.main()
