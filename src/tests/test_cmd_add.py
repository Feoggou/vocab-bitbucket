import unittest
from unittest.mock import patch

from vocabulary.word_creator import WordDefCreator, WordIdiomCreator
from vocabulary.word_updater import WordDefUpdater, WordIdiomsUpdater

from vocabulary.commands.cmd_add_def import AddDefCommand
from vocabulary.commands.cmd_add_idioms import AddIdiomsCommand


class AddCommandTest(unittest.TestCase):
    def test_addDef_whenWordDoesNotExist_useWordCreator(self):
        word_name = "a"

        with patch("vocabulary.utilities.get_vocab_words", autospec=True) as mock_get_words:
            mock_get_words.return_value = ["b", "c", "d"]

            cmd_add = AddDefCommand(word_name)

        mock_get_words.assert_called_once()
        self.assertEqual(type(cmd_add.impl), WordDefCreator)

    def test_addDef_whenWordExists_useWordUpdater(self):
        word_name = "a"

        with patch("vocabulary.utilities.get_vocab_words", autospec=True) as mock_get_words:
            mock_get_words.return_value = ["b", "a", "d"]

            cmd_add = AddDefCommand(word_name)

        mock_get_words.assert_called_once()
        self.assertEqual(type(cmd_add.impl), WordDefUpdater)

    def test_addIdiom_whenWordDoesNotExist_useWordCreator(self):
        word_name = "a"

        with patch("vocabulary.utilities.get_vocab_words", autospec=True) as mock_get_words:
            mock_get_words.return_value = ["b", "c", "d"]

            cmd_add = AddIdiomsCommand(word_name)

        mock_get_words.assert_called_once()
        self.assertEqual(type(cmd_add.impl), WordIdiomCreator)

    def test_addIdiom_whenWordExists_useWordUpdater(self):
        word_name = "a"

        with patch("vocabulary.utilities.get_vocab_words", autospec=True) as mock_get_words:
            mock_get_words.return_value = ["b", "a", "d"]

            cmd_add = AddIdiomsCommand(word_name)

        mock_get_words.assert_called_once()
        self.assertEqual(type(cmd_add.impl), WordIdiomsUpdater)


if __name__ == "__main__":
    unittest.main()
