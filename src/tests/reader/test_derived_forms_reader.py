import unittest
from unittest.mock import patch

from vocabulary.reader.derived_forms import DerivedFormsReader, ItemReaderWithSetOfPossibleValues


class DerivedFormsReaderTest(unittest.TestCase):
    def setUp(self):
        self.reader = DerivedFormsReader(msg="dummy")

        self.patcher_output = patch.object(DerivedFormsReader, "output_valid")
        self.patcher_read = patch.object(ItemReaderWithSetOfPossibleValues, "read")

        self.mock_output = self.patcher_output.start()
        self.mock_read = self.patcher_read.start()

    def tearDown(self):
        self.patcher_output.stop()
        self.patcher_read.stop()

    def test_read_yes(self):
        self.mock_read.return_value = "yes"

        result = self.reader.read()

        self.assertEqual(result, "yes")

    def test_read_y_means_yes(self):
        self.mock_read.return_value = "y"

        result = self.reader.read()

        self.assertEqual(result, "yes")

    def test_read_no(self):
        self.mock_read.return_value = "no"

        result = self.reader.read()

        self.assertEqual(result, "no")

    def test_read_n_means_no(self):
        self.mock_read.return_value = "n"

        result = self.reader.read()

        self.assertEqual(result, "no")


if __name__ == '__main__':
    unittest.main()
