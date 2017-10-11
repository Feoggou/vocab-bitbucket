import unittest
from unittest.mock import patch

from vocabulary.tag.catalog import Catalog
from vocabulary.tag.text_file import TextFile


class CatalogText(unittest.TestCase):
    def setUp(self):
        self.catalog = Catalog("<filename>")

    def test_read_catalog(self):
        with patch.object(TextFile, "read") as mock_read:
            mock_read.return_value = "a\nb\nc\n"

            items = self.catalog.read()

        self.assertEqual(items, ["a", "b", "c"])

    def test_whenCatalogDoesNotExist_read_returnsEmpty(self):
        with patch.object(TextFile, "read") as mock_read:
            mock_read.side_effect = FileNotFoundError()

            items = self.catalog.read()

        self.assertEqual(items, [])

    def test_update_catalog(self):
        with patch.object(TextFile, "write") as mock_write:
            self.catalog.replace_all_with(["a", "b", "c"])

        mock_write.assert_called_once_with("a\nb\nc\n")

    def test_rename_item(self):
        catalog = Catalog("<dummy_file_name>")

        old_items = ["a", "b", "old", "c"]
        expected_new_items = ["a", "b", "new", "c"]

        with patch.object(catalog, "read", autospec=True) as mock_read:
            mock_read.return_value = old_items

            with patch.object(catalog, "replace_all_with", autospec=True) as mock_replace:
                catalog.rename_item("old", "new")

        mock_read.assert_called_once()
        mock_replace.assert_called_once_with(expected_new_items)


if __name__ == '__main__':
    unittest.main()
