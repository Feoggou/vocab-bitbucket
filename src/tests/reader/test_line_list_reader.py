import unittest
from unittest.mock import patch

from vocabulary.reader.line_list import LineListReader
from vocabulary.reader.item import ItemReader


class LineListReaderTest(unittest.TestCase):
    def test_read_oneItem(self):
        reader = LineListReader("dummy")

        with patch.object(ItemReader, "read") as mock_read:
            mock_read.return_value = "item"

            result = reader.read()

        self.assertListEqual(result, ["item"])

    def test_read_twoItems(self):
        reader = LineListReader("dummy")

        with patch.object(ItemReader, "read") as mock_read:
            mock_read.return_value = "item1, item2"

            result = reader.read()

        self.assertListEqual(result, ["item1", "item2"])

    def test_read_noItem(self):
        reader = LineListReader("dummy")

        with patch.object(ItemReader, "read") as mock_read:
            mock_read.return_value = None

            result = reader.read()

        self.assertListEqual(result, [])


if __name__ == '__main__':
    unittest.main()
