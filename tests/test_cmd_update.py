import unittest
from unittest.mock import patch

from src.cmd_update_def import UpdateDefCommand
from src.def_group import DefGroup
from src.structure_reader import StructureReader


class UpdateCommandTest(unittest.TestCase):

    # TODO: - update when none exited
    #       - update when an item existed (does not replace)
    #       - check result = correct word_data

    def test_updateDef_createsDefGroup_loadsJsonFile_updatesJson_andSavesFile(self):
        word_name = "myword"
        update_cmd = UpdateDefCommand(word_name)
        created_def_group = "dummy_defgroup"

        initial_json = {"root_word": word_name}
        expected_updated_json = {"root_word": word_name, "def_groups": ["dummy_defgroup"]}

        with patch.object(UpdateDefCommand, "create_group", autospec=True) as mock_create_group:
            mock_create_group.return_value = created_def_group
            with patch.object(UpdateDefCommand, "load_json", autospec=True) as mock_load:
                mock_load.return_value = initial_json
                with patch.object(UpdateDefCommand, "save_json", autospec=True) as mock_save:

                    # word_data =
                    update_cmd.execute()

        mock_create_group.assert_called_once()
        mock_load.assert_called_once()
        mock_save.assert_called_once_with(update_cmd, expected_updated_json)


if __name__ == "__main__":
    unittest.main()
