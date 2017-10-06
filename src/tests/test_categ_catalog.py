import unittest
from unittest.mock import patch

import os

from vocabulary import config

from vocabulary.categ_catalog import CategCatalog


class CategCatalogTest(unittest.TestCase):
    def test_parentCatalog_pointsTo_correctFileName(self):
        catalog = CategCatalog()

        expected_file_name = os.path.join(config.OUTPUT_JSON_DIR, ".categ")

        self.assertEqual(catalog.file_path, expected_file_name)

    def test_rename_item(self):
        catalog = CategCatalog()

        old_items = ["a", "b", "old", "c"]
        expected_new_items = ["a", "b", "new", "c"]

        with patch.object(catalog, "read", autospec=True) as mock_read:
            mock_read.return_value = old_items

            with patch.object(catalog, "update", autospec=True) as mock_update:
                catalog.rename_item("old", "new")

        mock_read.assert_called_once()
        mock_update.assert_called_once_with(expected_new_items)


if __name__ == '__main__':
    unittest.main()
