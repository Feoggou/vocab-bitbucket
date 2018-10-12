import unittest
from unittest.mock import patch

from vocabulary.domain.entries.metadata import *


class MetadataTest(unittest.TestCase):
    @patch.object(ItemReader, "read")
    @patch.object(FrequencyReader, "read")
    def test_metadata(self, mock_frequency, mock_origin):

        expected_metadata = Metadata(origin="an origin", frequency=3)

        mock_origin.return_value = expected_metadata.origin
        mock_frequency.return_value = expected_metadata.frequency

        metadata = Metadata.read()

        self.assertEqual(metadata, expected_metadata)


if __name__ == '__main__':
    unittest.main()
