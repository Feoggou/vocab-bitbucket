import unittest
from unittest.mock import patch, ANY

from src.cmd_update_def import UpdateDefCommand
from src.structure_reader import StructureReader
from src.word_data import WordData
from src.word_loader import WordLoader
from src.word_saver import WordSaver


class UpdateCommandTest(unittest.TestCase):

    def setUp(self):
        self.my_def_group = "<my_def_group>"

        self.patcher_create_group = patch.object(UpdateDefCommand, "create_group", autospec=True)
        self.mock_create_group = self.patcher_create_group.start()
        self.mock_create_group.return_value = self.my_def_group

        self.patcher_save_word = patch.object(UpdateDefCommand, "save_word_data", autospec=True)
        self.mock_save_word = self.patcher_save_word.start()

        self.word_name = "myword"
        self.update_cmd = UpdateDefCommand(self.word_name)

    def tearDown(self):
        self.patcher_create_group.stop()
        self.patcher_save_word.stop()

    # TODO: - update when none exited
    #       - update when an item existed (does not replace)
    #       - check result = correct word_data
    #       - test against idioms

    def test_updateDef_createsDefGroup_loadsJsonFile_updatesJson_andSavesFile(self):
        old_word_data = WordData(self.word_name)
        new_word_data = WordData(self.word_name, def_group=[self.my_def_group])

        with patch.object(UpdateDefCommand, "load_word_data", autospec=True) as mock_load:
            mock_load.return_value = old_word_data

            # word_data =
            self.update_cmd.execute()

        self.mock_create_group.assert_called_once()
        mock_load.assert_called_once()
        self.mock_save_word.assert_called_once_with(self.update_cmd, new_word_data)

    def test_updateDef_whenOneItemExisted(self):
        # TODO: WordData needs to have data member "def_groups", not "def_group"
        old_word_data = WordData(self.word_name, def_group=["dummy_defgroup"])
        new_word_data = WordData(self.word_name, def_group=["dummy_defgroup", self.my_def_group])

        with patch.object(UpdateDefCommand, "load_word_data", autospec=True) as mock_load:
            mock_load.return_value = old_word_data

            self.update_cmd.execute()

        self.mock_save_word.assert_called_once_with(self.update_cmd, new_word_data)

    def test_updateDef_hadNoDefGroup_returns_wordDataObject(self):
        old_word_data = WordData(self.word_name)
        new_word_data = WordData(self.word_name, def_group=[self.my_def_group])

        with patch.object(UpdateDefCommand, "load_word_data", autospec=True) as mock_load:
            mock_load.return_value = old_word_data

            result = self.update_cmd.execute()

        self.assertEqual(result, new_word_data, msg="\n\nActual={}\nExpected={}\n".format(result, new_word_data))


class UpdateCommandMethodsTest(unittest.TestCase):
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
        word_data = WordData(word_name)

        with patch.object(WordLoader, "load") as mock_load:
            mock_load.return_value = word_data

            result = update_cmd.load_word_data()

        mock_load.assert_called_once_with(word_name)
        self.assertEqual(result, word_data)

    def test_saveWordData_calls_wordSaver(self):
        word_name = "myword"
        update_cmd = UpdateDefCommand(word_name)
        word_data = WordData(word_name)

        with patch.object(WordSaver, "save", autospec=True) as mock_save:
            update_cmd.save_word_data(word_data)

        mock_save.assert_called_once_with(ANY, word_data)


if __name__ == "__main__":
    unittest.main()
