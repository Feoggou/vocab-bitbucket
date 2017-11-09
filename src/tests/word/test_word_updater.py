import unittest
from unittest.mock import patch, ANY

from vocabulary.word.word import Word
from vocabulary.word.updater import DefinitionUpdater
from vocabulary.word.loader import WordLoader
from vocabulary.word.saver import WordSaver

from vocabulary.entries.definition import Definition
from vocabulary.utilities import Printer


class WordUpdaterTest(unittest.TestCase):
    def test_createGroup_calls_structureReader(self):
        updater = DefinitionUpdater("root_word")
        expected_read = "<dummy>"

        with patch.object(Printer, "output_message"):
            with patch.object(Definition, "read") as mock_read:
                mock_read.return_value = expected_read

                result = updater._create_entry()

        mock_read.assert_called_once()
        self.assertEqual(result, expected_read)

    def test_loadWordData_calls_wordLoader(self):
        word_name = "myword"
        updater = DefinitionUpdater(word_name)
        word = Word(word_name)

        with patch.object(WordLoader, "load") as mock_load:
            mock_load.return_value = word

            result = updater._load_word()

        mock_load.assert_called_once_with(word_name)
        self.assertEqual(result, word)

    def test_saveWordData_calls_wordSaver(self):
        word_name = "myword"
        updater = DefinitionUpdater(word_name)
        word = Word(word_name)

        with patch.object(WordSaver, "save", autospec=True) as mock_save:
            updater._save_word(word)

        mock_save.assert_called_once_with(ANY, word)


if __name__ == "__main__":
    unittest.main()
