import unittest
from unittest.mock import patch

from vocabulary.word.word_creator import WordDefCreator, WordIdiomCreator
from vocabulary.word.word_updater import WordDefUpdater, WordIdiomsUpdater

from vocabulary.commands.cmd_add_def import AddDefCommand
from vocabulary.commands.cmd_add_idioms import AddIdiomsCommand


class AddCommandTest(unittest.TestCase):
    def test_addDef_whenWordDoesNotExist_useWordCreator(self):
        word_name = "a"
        cmd_add = AddDefCommand(word_name)

        with patch("vocabulary.utilities.get_vocab_words", autospec=True) as mock_get_words:
            mock_get_words.return_value = ["b", "c", "d"]
            with patch.object(cmd_add, "_execute") as mock_exec:

                cmd_add.execute()

        mock_get_words.assert_called_once()
        mock_exec.assert_called_once()
        self.assertEqual(type(cmd_add._impl), WordDefCreator)

    def test_addDef_whenWordExists_useWordUpdater(self):
        word_name = "a"
        cmd_add = AddDefCommand(word_name)

        with patch("vocabulary.utilities.get_vocab_words", autospec=True) as mock_get_words:
            mock_get_words.return_value = ["b", "a", "d"]
            with patch.object(cmd_add, "_execute") as mock_exec:

                cmd_add.execute()

        mock_get_words.assert_called_once()
        mock_exec.assert_called_once()
        self.assertEqual(type(cmd_add._impl), WordDefUpdater)

    def test_addIdiom_whenWordDoesNotExist_useWordCreator(self):
        word_name = "a"
        cmd_add = AddIdiomsCommand(word_name)

        with patch("vocabulary.utilities.get_vocab_words", autospec=True) as mock_get_words:
            mock_get_words.return_value = ["b", "c", "d"]
            with patch.object(cmd_add, "_execute") as mock_exec:

                cmd_add.execute()

        mock_get_words.assert_called_once()
        mock_exec.assert_called_once()
        self.assertEqual(type(cmd_add._impl), WordIdiomCreator)

    def test_addIdiom_whenWordExists_useWordUpdater(self):
        word_name = "a"
        cmd_add = AddIdiomsCommand(word_name)

        with patch("vocabulary.utilities.get_vocab_words", autospec=True) as mock_get_words:
            mock_get_words.return_value = ["b", "a", "d"]
            with patch.object(cmd_add, "_execute") as mock_exec:

                cmd_add.execute()

        mock_get_words.assert_called_once()
        mock_exec.assert_called_once()
        self.assertEqual(type(cmd_add._impl), WordIdiomsUpdater)


if __name__ == "__main__":
    unittest.main()
