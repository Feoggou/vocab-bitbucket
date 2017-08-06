import unittest
from unittest.mock import patch

from src.cmd_update_def import UpdateDefCommand


class UpdateCommandTest(unittest.TestCase):

    # TODO: - update when none exited
    #       - update when an item existed (does not replace)
    #       - check result = correct word_data

    @patch.object(UpdateDefCommand, "create_group", autospec=True)
    @patch.object(UpdateDefCommand, "load_json", autospec=True)
    @patch.object(UpdateDefCommand, "save_json", autospec=True)
    def test_updateDef_createsDefGroup_loadsJsonFile_updatesJson_andSavesFile(self, mock_save, mock_load,
                                                                              mock_create_group):
        word_name = "myword"
        update_cmd = UpdateDefCommand(word_name)
        created_def_group = "dummy_defgroup"

        initial_json = {"root_word": word_name}
        expected_updated_json = {"root_word": word_name, "def_groups": ["dummy_defgroup"]}

        mock_load.return_value = initial_json
        mock_create_group.return_value = created_def_group

        # word_data =
        update_cmd.execute()

        mock_create_group.assert_called_once()
        mock_load.assert_called_once()
        mock_save.assert_called_once_with(update_cmd, expected_updated_json)

    @patch.object(UpdateDefCommand, "create_group", autospec=True)
    @patch.object(UpdateDefCommand, "load_json", autospec=True)
    @patch.object(UpdateDefCommand, "save_json", autospec=True)
    def test_updateDef_whenOneItemExisted(self, mock_save, mock_load,mock_create_group):
        word_name = "myword"
        update_cmd = UpdateDefCommand(word_name)
        created_def_group = "defgroup2"

        initial_json = {"root_word": word_name, "def_groups": ["dummy_defgroup"]}
        expected_updated_json = {"root_word": word_name, "def_groups": ["dummy_defgroup", "defgroup2"]}

        mock_load.return_value = initial_json
        mock_create_group.return_value = created_def_group

        # word_data =
        update_cmd.execute()

        mock_save.assert_called_once_with(update_cmd, expected_updated_json)


if __name__ == "__main__":
    unittest.main()
