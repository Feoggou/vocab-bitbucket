import unittest
from unittest.mock import patch

from vocabulary.reader.line_list import LineListReader
from vocabulary.reader.parent import ParentReader

from vocabulary.tag.parent_catalog import ParentCatalog


class ParentReaderTest(unittest.TestCase):
    def test_readParents_allItemsExistInCatalog(self):
        reader = ParentReader(msg="dummy")
        catalog_parents = ["p1", "p2", "p3", "p4"]
        read_parents = ["p1", "p3"]

        with patch.object(ParentCatalog, "read") as mock_catalog_read:
            mock_catalog_read.return_value = catalog_parents
            with patch.object(ParentReader, "output_existing") as mock_output:
                with patch.object(LineListReader, "read") as mock_line_read:
                    mock_line_read.return_value = read_parents
                    result = reader.read()

        mock_line_read.assert_called_once()
        mock_output.assert_called_once_with(catalog_parents)
        self.assertListEqual(result, read_parents)

    def test_readParents_allItemsAreNew(self):
        reader = ParentReader(msg="dummy")
        catalog_parents = ["p1", "p2", "p3", "p4"]
        read_parents = ["p5", "p6"]

        with patch.object(ParentCatalog, "read") as mock_catalog_read:
            mock_catalog_read.return_value = catalog_parents
            with patch.object(ParentReader, "output_existing"):
                with patch.object(LineListReader, "read") as mock_line_read:
                    mock_line_read.return_value = read_parents
                    with patch.object(ParentCatalog, "add_items") as mock_catalog_add:
                        result = reader.read()

        mock_line_read.assert_called_once()
        mock_catalog_add.assert_called_once_with(read_parents)
        self.assertListEqual(result, read_parents)

    def test_readParents_someItemsAreNew(self):
        reader = ParentReader(msg="dummy")
        catalog_parents = ["p1", "p2", "p3", "p4"]
        read_parents = ["p2", "p5"]
        new_items = ["p5"]

        with patch.object(ParentCatalog, "read") as mock_catalog_read:
            mock_catalog_read.return_value = catalog_parents
            with patch.object(ParentReader, "output_existing"):
                with patch.object(LineListReader, "read") as mock_line_read:
                    mock_line_read.return_value = read_parents
                    with patch.object(ParentCatalog, "add_items") as mock_catalog_add:
                        result = reader.read()

        mock_line_read.assert_called_once()
        mock_catalog_add.assert_called_once_with(new_items)
        self.assertListEqual(result, read_parents)

    def test_readParents_unordered(self):
        reader = ParentReader(msg="dummy")
        catalog_parents = ["p1", "p3", "p5"]
        read_parents = ["p2", "p0", "p6", "p1", "p4"]
        new_items = ["p0", "p2", "p4", "p6"]

        with patch.object(ParentCatalog, "read") as mock_catalog_read:
            mock_catalog_read.return_value = catalog_parents
            with patch.object(ParentReader, "output_existing"):
                with patch.object(LineListReader, "read") as mock_line_read:
                    mock_line_read.return_value = read_parents
                    with patch.object(ParentCatalog, "add_items") as mock_catalog_add:
                        result = reader.read()

        mock_line_read.assert_called_once()
        mock_catalog_add.assert_called_once_with(new_items)
        self.assertListEqual(result, read_parents)


if __name__ == '__main__':
    unittest.main()
