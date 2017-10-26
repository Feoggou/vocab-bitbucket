import unittest
from unittest.mock import patch

from vocabulary.reader.structure import StructureReader, Readable
from vocabulary.utilities import Printer


class StructureReaderTest(unittest.TestCase):
    def test_read(self):
        expected_structure = "this_structure"
        reader = StructureReader(cls=Readable, msg="dummy")

        with patch.object(Printer, "output_message") as mock_print:
            with patch.object(Readable, "read") as mock_read:
                mock_read.return_value = expected_structure
                result = reader.read()

        mock_read.assert_called_once()
        mock_print.assert_called_once_with(reader.msg)

        self.assertEqual(result, expected_structure)


if __name__ == '__main__':
    unittest.main()
