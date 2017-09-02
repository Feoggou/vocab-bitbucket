import unittest
from unittest.mock import patch

from vocabulary.reader.structure_reader import StructureReader
from vocabulary.reader.item_reader import ItemReader
from vocabulary.groups.word_info import WordInfo


class WordReaderTest(unittest.TestCase):

    def test_read_word(self):
        """
        Input: an empty word_info and a WordReader()
        Output: The word_info is filled with info
        Expected behavior: must call the 'read' method on each attribute of word_info
        """

        reader = StructureReader(WordInfo)
        expected_word_info = WordInfo(root_word="happy", origin="origin", frequency="4")

        with patch.object(ItemReader, "read", autospec=True) as mock_item:
            mock_item.side_effect = ["origin","4", []]

            result = reader.read()

        self.assertEqual(result, expected_word_info,
                         "\n\nexpected={}\nactual={}\n\n".format(str(expected_word_info), str(result)))

    def test_whenInputIs_emptyLine_ItemReaderReturns_None(self):
        item_reader = ItemReader("")

        with patch('vocabulary.reader.item_reader.input') as mock_input:
            mock_input.return_value = ""

            actual = item_reader.read()

        self.assertEqual(actual, None)


if __name__ == '__main__':
    unittest.main()
