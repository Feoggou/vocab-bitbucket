import unittest
from unittest.mock import patch

from src.cmd_update_def import UpdateDefCommand


class UpdateCommandTest(unittest.TestCase):

    def setUp(self):
        self.my_def_group = "<my_def_group>"

        self.patcher_create_group = patch.object(UpdateDefCommand, "create_group", autospec=True)
        self.mock_create_group = self.patcher_create_group.start()
        self.mock_create_group.return_value = self.my_def_group

        self.patcher_save_json = patch.object(UpdateDefCommand, "save_json", autospec=True)
        self.mock_save_json = self.patcher_save_json.start()

        self.word_name = "myword"
        self.update_cmd = UpdateDefCommand(self.word_name)

    def tearDown(self):
        self.patcher_create_group.stop()
        self.patcher_save_json.stop()

    # TODO: - update when none exited
    #       - update when an item existed (does not replace)
    #       - check result = correct word_data
    #       - test against idioms

    def test_updateDef_createsDefGroup_loadsJsonFile_updatesJson_andSavesFile(self):
        initial_json = {"root_word": self.word_name}
        expected_updated_json = {"root_word": self.word_name, "def_groups": [self.my_def_group]}

        with patch.object(UpdateDefCommand, "load_json", autospec=True) as mock_load:
            mock_load.return_value = initial_json

            # word_data =
            self.update_cmd.execute()

        self.mock_create_group.assert_called_once()
        mock_load.assert_called_once()
        self.mock_save_json.assert_called_once_with(self.update_cmd, expected_updated_json)

    def test_updateDef_whenOneItemExisted(self):
        initial_json = {"root_word": self.word_name, "def_groups": ["dummy_defgroup"]}
        expected_updated_json = {"root_word": self.word_name, "def_groups": ["dummy_defgroup", self.my_def_group]}

        with patch.object(UpdateDefCommand, "load_json", autospec=True) as mock_load:
            mock_load.return_value = initial_json

            self.update_cmd.execute()

        self.mock_save_json.assert_called_once_with(self.update_cmd, expected_updated_json)


if __name__ == "__main__":
    unittest.main()
