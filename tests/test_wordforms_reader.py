import unittest
from unittest.mock import patch

from src.structure_reader import StructureReader
from src.line_list_reader import LineListReader
from src.item_reader import ItemReader
from src.word_forms import WordForms


class WordFormsReaderTest(unittest.TestCase):

    def test_readAttribute_defGroup(self):
        reader = StructureReader(WordForms, "Word Forms")
        expected_word_forms = WordForms(noun=["eater"], art="", adj=["eatable"], pron="<nothing>", num="",
                                        verb=["eat", "eats", "eating", "ate", "eaten"], adv="", prep="", conj="",
                                        interj="")

        with patch.object(StructureReader, "print_msg"):
            with patch.object(LineListReader, "read", autospec=True) as mock_list:
                mock_list.side_effect = [
                    ["eater"], ["eatable"], ["eat", "eats", "eating", "ate", "eaten"]
                ]

                with patch.object(ItemReader, "read", autospec=True) as mock_item:
                    mock_item.side_effect = [
                        "", "<nothing>", "", "", "", "", ""
                    ]
                    group = reader.read()

        self.assertEqual(group, expected_word_forms,
                         "\nactual={}\nexpected={}\n\n".format(str(group), str(expected_word_forms)))


if __name__ == '__main__':
    unittest.main()
