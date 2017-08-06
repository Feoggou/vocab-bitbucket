import unittest
from unittest.mock import patch

from src.structure_reader import StructureReader
from src.list_reader import ListReader
from src.line_list_reader import LineListReader
from src.item_reader import ItemReader
from src.def_group import DefGroup


class DefGroupReaderTest(unittest.TestCase):

    @patch.object(LineListReader, "read", autospec=True)
    @patch.object(ListReader, "read", autospec=True)
    @patch.object(ItemReader, "read", autospec=True)
    def test_readAttribute_defGroup(self, mock_item, mock_list, mock_line_list):
        mock_item.side_effect = ["gvalue", "def", "notes", 3]
        mock_list.side_effect = [["ex1", "ex2"]]
        mock_line_list.side_effect = [["categ1", "categ2"], ["applies"], ["similar"]]

        reader = StructureReader(DefGroup, "Group")
        expected_def_group = DefGroup(gram_value="gvalue", definition="def",
                                      examples=["ex1", "ex2"], categories=["categ1", "categ2"], applies_to=["applies"],
                                      similar=["similar"], notes="notes", usefulness=3)

        with patch.object(StructureReader, "print_msg"):
            group = reader.read()

        self.assertEqual(group, expected_def_group,
                         "\nactual={}\nexpected={}\n\n".format(str(group), str(expected_def_group)))


if __name__ == '__main__':
    unittest.main()
