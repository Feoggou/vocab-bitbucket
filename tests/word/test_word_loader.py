import unittest
from unittest.mock import patch, ANY

from vocabulary.entries.word_builder import WordBuilder
from vocabulary.entries.metadata import Metadata
from vocabulary.entries.derived_forms import DerivedForms

from vocabulary.word.loader import WordLoader
from vocabulary.word.word import Word


class WordLoaderTest(unittest.TestCase):
    # must: find file, read json, create Word, load metadata, load definitions, load forms,
    #       load idioms, return word
    #   TODO: Should rename "Word" -> "Word" and Metadata -> WordMetadata
    def test_load_readsFile_buildsWord_returnsWord(self):
        word_name = "myword"
        loaded_json = {"root_word": word_name, "definitions": ["<definition>"]}

        expected_word = Word(root_word=word_name, definitions=["<definition>"])
        word_loader = WordLoader()

        with patch.object(word_loader, "_read_file", autospec=True) as mock_read:
            mock_read.return_value = loaded_json
            with patch.object(word_loader, "_build", autospec=True) as mock_build:
                mock_build.return_value = expected_word

                word = word_loader.load(word_name)

        mock_read.assert_called_once_with(word_name)
        mock_build.assert_called_once_with(word_name, loaded_json)

        self.assertEqual(word, expected_word)

    def test_build(self):
        word_loader = WordLoader()
        json_object = {"dummy": "object"}
        word_name = "myword"

        expected_word = Word(root_word=word_name, metadata=Metadata(origin="<origin>", frequency=3),
                             derived_forms=DerivedForms(), definitions=["<definition>"], idioms=["<idiom>"])

        with patch.object(WordBuilder, "build_metadata", autospec=True) as mock_build_metadata:
            mock_build_metadata.return_value = Metadata(origin="<origin>", frequency=3)

            with patch.object(WordBuilder, "build_forms", autospec=True) as mock_build_forms:
                mock_build_forms.return_value = DerivedForms()

                with patch.object(WordBuilder, "build_definitions", autospec=True) as mock_build_definitions:
                    mock_build_definitions.return_value = ["<definition>"]

                    with patch.object(WordBuilder, "build_idioms", autospec=True) as mock_build_idioms:
                        mock_build_idioms.return_value = ["<idiom>"]

                        word = word_loader._build(word_name, json_object)

        mock_build_metadata.assert_called_once_with(ANY, json_object)
        mock_build_forms.assert_called_once_with(ANY, json_object)
        mock_build_definitions.assert_called_once_with(ANY, json_object)
        mock_build_idioms.assert_called_once_with(ANY, json_object)

        self.assertEqual(word, expected_word, "\n\nActual={}\nExpected={}\n".format(word, expected_word))


if __name__ == "__main__":
    unittest.main()
