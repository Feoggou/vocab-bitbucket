import unittest
from unittest.mock import patch, call

from vocabulary.reader.usefulness import UsefulnessReader
from vocabulary.reader.item import ItemReader


class UsefulnessReaderTest(unittest.TestCase):
    def test_read_validValue(self):
        reader = UsefulnessReader(msg="dummy")

        expected_value = "expected"

        with patch.object(reader, "output_valid") as mock_output:
            with patch.object(reader, "is_valid") as mock_is_valid:
                mock_is_valid.side_effect = [False, True]
                with patch.object(ItemReader, "read") as mock_read:
                    mock_read.return_value = expected_value

                    result = reader.read()

        self.assertEqual(result, expected_value)
        mock_output.assert_called_once()
        mock_is_valid.assert_has_calls([call(None), call(expected_value)])

    def test_read_invalidValue_thenValid(self):
        reader = UsefulnessReader(msg="dummy")

        bad_value = "bad value"
        good_value = "expected"

        with patch.object(reader, "output_valid"):
            with patch.object(reader, "is_valid") as mock_is_valid:
                mock_is_valid.side_effect = [False, False, True]
                with patch.object(ItemReader, "read") as mock_read:
                    mock_read.side_effect = [bad_value, good_value]

                    result = reader.read()

        self.assertEqual(result, good_value)
        mock_is_valid.assert_has_calls([call(None), call(bad_value), call(good_value)])


if __name__ == '__main__':
    unittest.main()
