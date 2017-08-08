import unittest
from unittest.mock import patch, ANY

from src.cmd_update_def import UpdateDefCommand
from src.structure_reader import StructureReader
from src.word import Word
from src.word_loader import WordLoader
from src.word_saver import WordSaver


# TODO UpdateDefCommand -> UpdateCommand
class UpdateCommandTest(unittest.TestCase):
    def test_createGroup_calls_structureReader(self):
        update_cmd = UpdateDefCommand("root_word")
        expected_read = "<dummy>"

        with patch.object(StructureReader, "read", autospec=True) as mock_read:
            mock_read.return_value = expected_read

            result = update_cmd.create_group()

        mock_read.assert_called_once()
        self.assertEqual(result, expected_read)

    def test_loadWordData_calls_wordLoader(self):
        word_name = "myword"
        update_cmd = UpdateDefCommand(word_name)
        word = Word(word_name)

        with patch.object(WordLoader, "load") as mock_load:
            mock_load.return_value = word

            result = update_cmd.load_word()

        mock_load.assert_called_once_with(word_name)
        self.assertEqual(result, word)

    def test_saveWordData_calls_wordSaver(self):
        word_name = "myword"
        update_cmd = UpdateDefCommand(word_name)
        word = Word(word_name)

        with patch.object(WordSaver, "save", autospec=True) as mock_save:
            update_cmd.save_word(word)

        mock_save.assert_called_once_with(ANY, word)


if __name__ == "__main__":
    unittest.main()
