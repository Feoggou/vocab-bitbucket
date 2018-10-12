import unittest
from unittest.mock import patch

from vocabulary.app.word.creator import DefinitionCreator, IdiomCreator
from vocabulary.app.word.updater import DefinitionUpdater, IdiomUpdater

from vocabulary.cli.commands.add_definition import AddDefinitionCommand
from vocabulary.cli.commands.add_idioms import AddIdiomCommand


class AddCommandTest(unittest.TestCase):
    def test_addDefinition_whenWordDoesNotExist_useWordCreator(self):
        word_name = "a"
        cmd_add = AddDefinitionCommand(word_name)

        with patch("vocabulary.utils.utilities.get_vocab_words", autospec=True) as mock_get_words:
            mock_get_words.return_value = ["b", "c", "d"]
            with patch.object(cmd_add, "_execute") as mock_exec:

                cmd_add.execute()

        mock_get_words.assert_called_once()
        mock_exec.assert_called_once()
        self.assertEqual(type(cmd_add._impl), DefinitionCreator)

    def test_addDefinition_whenWordExists_useWordUpdater(self):
        word_name = "a"
        cmd_add = AddDefinitionCommand(word_name)

        with patch("vocabulary.utils.utilities.get_vocab_words", autospec=True) as mock_get_words:
            mock_get_words.return_value = ["b", "a", "d"]
            with patch.object(cmd_add, "_execute") as mock_exec:

                cmd_add.execute()

        mock_get_words.assert_called_once()
        mock_exec.assert_called_once()
        self.assertEqual(type(cmd_add._impl), DefinitionUpdater)

    def test_addIdiom_whenWordDoesNotExist_useWordCreator(self):
        word_name = "a"
        cmd_add = AddIdiomCommand(word_name)

        with patch("vocabulary.utils.utilities.get_vocab_words", autospec=True) as mock_get_words:
            mock_get_words.return_value = ["b", "c", "d"]
            with patch.object(cmd_add, "_execute") as mock_exec:

                cmd_add.execute()

        mock_get_words.assert_called_once()
        mock_exec.assert_called_once()
        self.assertEqual(type(cmd_add._impl), IdiomCreator)

    def test_addIdiom_whenWordExists_useWordUpdater(self):
        word_name = "a"
        cmd_add = AddIdiomCommand(word_name)

        with patch("vocabulary.utils.utilities.get_vocab_words", autospec=True) as mock_get_words:
            mock_get_words.return_value = ["b", "a", "d"]
            with patch.object(cmd_add, "_execute") as mock_exec:

                cmd_add.execute()

        mock_get_words.assert_called_once()
        mock_exec.assert_called_once()
        self.assertEqual(type(cmd_add._impl), IdiomUpdater)


if __name__ == "__main__":
    unittest.main()
