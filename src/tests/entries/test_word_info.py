import unittest
from unittest.mock import patch

from vocabulary.entries.word_info import *


class WordInfoTest(unittest.TestCase):
    @patch.object(ItemReader, "read")
    @patch.object(FrequencyReader, "read")
    def test_word_info(self, mock_frequency, mock_origin):

        expected_word_info = Metadata(origin="an origin", frequency=3)

        mock_origin.return_value = expected_word_info.origin
        mock_frequency.return_value = expected_word_info.frequency

        word_info = Metadata.read()

        self.assertEqual(word_info, expected_word_info)


if __name__ == '__main__':
    unittest.main()
