import unittest
from unittest.mock import patch

from src.structure_reader import StructureReader
from src.line_list_reader import LineListReader
from src.item_reader import ItemReader
from src.word_forms import WordForms


class WordFormsReaderTest(unittest.TestCase):

    @patch.object(LineListReader, "read", autospec=True)
    @patch.object(ItemReader, "read", autospec=True)
    def test_readAttribute_defGroup(self, mock_item, mock_list):
        mock_item.side_effect = ["", "<nothing>", "", "", "", "", ""]
        mock_list.side_effect = [["eater"], ["eatable"], ["eat", "eats", "eating", "ate", "eaten"]]

        reader = StructureReader(WordForms, "Word Forms")
        expected_word_forms = WordForms(noun=["eater"], art="", adj=["eatable"], pron="<nothing>", num="",
                                        verb=["eat", "eats", "eating", "ate", "eaten"], adv="", prep="", conj="",
                                        interj="")

        with patch.object(StructureReader, "print_msg"):
            group = reader.read()

        self.assertEqual(group, expected_word_forms,
                         "\nactual={}\nexpected={}\n\n".format(str(group), str(expected_word_forms)))


if __name__ == '__main__':
    unittest.main()
