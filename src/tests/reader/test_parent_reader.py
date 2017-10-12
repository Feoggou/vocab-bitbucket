import unittest
from unittest.mock import patch

from vocabulary.reader.line_list import LineListReader
from vocabulary.reader.parent import ParentReader

from vocabulary.tag.parent_catalog import ParentCatalog


# TODO: refactor
class ParentReaderTest(unittest.TestCase):
    def setUp(self):
        self.reader = ParentReader(msg="dummy")

        self.patcher_catalog_read = patch.object(ParentCatalog, "read")
        self.patcher_output = patch.object(ParentReader, "output_existing")
        self.patcher_line_read = patch.object(LineListReader, "read")
        self.patcher_catalog_update = patch.object(ParentCatalog, "update_with")

        self.mock_catalog_read = self.patcher_catalog_read.start()
        self.mock_output = self.patcher_output.start()
        self.mock_line_read = self.patcher_line_read.start()
        self.mock_catalog_update = self.patcher_catalog_update.start()

    def tearDown(self):
        self.patcher_catalog_read.stop()
        self.patcher_output.stop()
        self.patcher_line_read.stop()
        self.patcher_catalog_update.stop()

    def test_readParents_allItemsExistInCatalog(self):
        catalog_parents = ["p1", "p2", "p3", "p4"]
        read_parents = ["p1", "p3"]

        self.mock_catalog_read.return_value = catalog_parents
        self.mock_line_read.return_value = read_parents

        with patch.object(ParentCatalog, "replace_all_with") as mock_replace:
            result = self.reader.read()

        self.mock_line_read.assert_called_once()
        self.mock_output.assert_called_once_with(catalog_parents)
        self.assertListEqual(result, read_parents)
        mock_replace.assert_not_called()

    def test_readParents_allItemsAreNew(self):
        catalog_parents = ["p1", "p2", "p3", "p4"]
        read_parents = ["p5", "p6"]

        self.mock_catalog_read.return_value = catalog_parents
        self.mock_line_read.return_value = read_parents

        result = self.reader.read()

        self.mock_line_read.assert_called_once()
        self.mock_catalog_update.assert_called_once_with(read_parents)
        self.assertListEqual(result, read_parents)

    def test_readParents_someItemsAreNew(self):
        catalog_parents = ["p1", "p2", "p3", "p4"]
        read_parents = ["p2", "p5"]

        self.mock_catalog_read.return_value = catalog_parents
        self.mock_line_read.return_value = read_parents

        result = self.reader.read()

        self.mock_line_read.assert_called_once()
        self.mock_catalog_update.assert_called_once_with(read_parents)
        self.assertListEqual(result, read_parents)

    def test_readParents_unordered(self):
        catalog_parents = ["p1", "p3", "p5"]
        read_parents = ["p2", "p0", "p6", "p1", "p4"]

        self.mock_catalog_read.return_value = catalog_parents
        self.mock_line_read.return_value = read_parents

        result = self.reader.read()

        self.mock_line_read.assert_called_once()
        self.mock_catalog_update.assert_called_once_with(read_parents)
        self.assertListEqual(result, read_parents)


if __name__ == '__main__':
    unittest.main()
