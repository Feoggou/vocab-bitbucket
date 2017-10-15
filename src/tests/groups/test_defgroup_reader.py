import unittest
from unittest.mock import patch

from vocabulary.reader.structure import StructureReader
from vocabulary.reader.list import ListReader
from vocabulary.reader.category import CategoryReader
from vocabulary.reader.applies import AppliesReader
from vocabulary.reader.parent import ParentReader
from vocabulary.reader.style import StyleReader
from vocabulary.reader.item import ItemReader

from vocabulary.groups.def_group import DefGroup


class DefGroupReaderTest(unittest.TestCase):
    @patch.object(StyleReader, "read", autospec=True)
    @patch.object(ParentReader, "read", autospec=True)
    @patch.object(AppliesReader, "read", autospec=True)
    @patch.object(CategoryReader, "read", autospec=True)
    @patch.object(ListReader, "read", autospec=True)
    @patch.object(ItemReader, "read", autospec=True)
    def test_readAttribute_defGroup(self, mock_item, mock_list, mock_categ, mock_applies, mock_parent, mock_style):
        mock_item.side_effect = ["noun", "def", "notes", "3"]
        mock_list.side_effect = [["ex1", "ex2"]]
        mock_categ.return_value = ["categ1", "categ2"]
        mock_applies.return_value = ["applies"]
        mock_parent.return_value = ["parent"]
        mock_style.return_value = ["style"]

        reader = StructureReader(DefGroup, "Group")
        expected_def_group = DefGroup(gram_value="noun", definition="def",
                                      examples=["ex1", "ex2"], categories=["categ1", "categ2"], applies_to=["applies"],
                                      parents=["parent"], styles=["style"], notes="notes", usefulness="3")

        with patch.object(StructureReader, "print_msg"):
            group = reader.read()

        self.assertEqual(group, expected_def_group,
                         "\nactual={}\nexpected={}\n\n".format(str(group), str(expected_def_group)))


if __name__ == '__main__':
    unittest.main()
