import unittest
from unittest.mock import patch

from vocabulary.reader.non_empty import NonEmptyReader
from vocabulary.reader.item import ItemReader


class NotEmptyItemReaderTest(unittest.TestCase):
    def setUp(self):
        self.reader = NonEmptyReader("dummy")
        self.patcher_read = patch.object(ItemReader, "read")

        self.mock_read = self.patcher_read.start()

    def tearDown(self):
        self.patcher_read.stop()

    def test_read_oneItem(self):
        self.mock_read.return_value = "item"

        result = self.reader.read()

        self.assertEqual(result, "item")

    def test_read_empty_then_not_empty(self):
        self.mock_read.side_effect = [None, "item"]

        result = self.reader.read()

        self.assertEqual(result, "item")


if __name__ == '__main__':
    unittest.main()
