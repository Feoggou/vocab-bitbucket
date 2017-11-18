import unittest
from unittest.mock import patch

from vocabulary.reader.item import ItemReader
from vocabulary.reader.frequency import FrequencyReader

from vocabulary.entries.word_info import Metadata
from vocabulary.utilities import Printer


class WordReaderTest(unittest.TestCase):

    def test_read_word(self):
        """
        Input: an empty word_info and a WordReader()
        Output: The word_info is filled with info
        Expected behavior: must call the 'read' method on each attribute of word_info
        """

        expected_word_info = Metadata(origin="origin", frequency=4)

        with patch.object(Printer, "output_message"):
            with patch.object(ItemReader, "read", autospec=True) as mock_item:
                mock_item.return_value = "origin"
                with patch.object(FrequencyReader, "read", autospec=True) as mock_frequency:
                    mock_frequency.return_value = 4

                    result = Metadata.read()

        self.assertEqual(result, expected_word_info,
                         "\n\nexpected={}\nactual={}\n\n".format(str(expected_word_info), str(result)))

    def test_whenInputIs_emptyLine_ItemReaderReturns_None(self):
        item_reader = ItemReader("")

        with patch('vocabulary.reader.item.input') as mock_input:
            mock_input.return_value = ""

            actual = item_reader.read()

        self.assertEqual(actual, None)


if __name__ == '__main__':
    unittest.main()
