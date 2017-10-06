import unittest
from unittest.mock import patch

from vocabulary.parent_catalog import ParentCatalog
from vocabulary.text_file import TextFile


class CatalogText(unittest.TestCase):
    def setUp(self):
        self.catalog = ParentCatalog()

    def test_read_catalog(self):
        with patch.object(TextFile, "read") as mock_read:
            mock_read.return_value = "a\nb\nc\n"

            items = self.catalog.read()

        self.assertEqual(items, ["a", "b", "c"])

    def test_update_catalog(self):
        with patch.object(TextFile, "write") as mock_write:
            self.catalog.update(["a", "b", "c"])

        mock_write.assert_called_once_with("a\nb\nc")


if __name__ == '__main__':
    unittest.main()
