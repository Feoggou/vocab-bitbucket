import unittest
from unittest.mock import patch

from vocabulary.parent_catalog import ParentCatalog
from vocabulary.text_file import TextFile


class CatalogText(unittest.TestCase):
    def test_read_catalog(self):
        catalog = ParentCatalog("file_path")

        with patch.object(TextFile, "read") as mock_read:
            mock_read.return_value = "a\nb\nc\n"

            items = catalog._read()

        self.assertEqual(items, ["a", "b", "c"])

    def test_update_catalog(self):
        catalog = ParentCatalog("file_path")

        with patch.object(TextFile, "write") as mock_write:
            catalog._update(["a", "b", "c"])

        mock_write.assert_called_once_with("a\nb\nc")


class ParentCatalogTest(unittest.TestCase):
    def test_rename_item(self):
        catalog = ParentCatalog("file_path")

        old_items = ["a", "b", "old", "c"]
        expected_new_items = ["a", "b", "new", "c"]

        with patch.object(catalog, "_read", autospec=True) as mock_read:
            mock_read.return_value = old_items

            with patch.object(catalog, "_update", autospec=True) as mock_update:
                catalog.rename_item("old", "new")

        mock_read.assert_called_once()
        mock_update.assert_called_once_with(expected_new_items)


if __name__ == '__main__':
    unittest.main()
