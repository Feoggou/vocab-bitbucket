import unittest
from unittest.mock import patch

from vocabulary.reader.structure_reader import StructureReader
from vocabulary.reader.list_reader import ListReader
from vocabulary.reader.categories_reader import CategReader
from vocabulary.reader.applies_reader import AppliesReader
from vocabulary.reader.similar_reader import SimilarReader

from vocabulary.reader.item_reader import ItemReader
from vocabulary.groups.def_group import DefGroup


class DefGroupReaderTest(unittest.TestCase):

    @patch.object(SimilarReader, "read", autospec=True)
    @patch.object(AppliesReader, "read", autospec=True)
    @patch.object(CategReader, "read", autospec=True)
    @patch.object(ListReader, "read", autospec=True)
    @patch.object(ItemReader, "read", autospec=True)
    def test_readAttribute_defGroup(self, mock_item, mock_list, mock_categ, mock_applies, mock_similar):
        mock_item.side_effect = ["noun", "def", "notes", "3"]
        mock_list.side_effect = [["ex1", "ex2"]]
        mock_categ.return_value = ["categ1", "categ2"]
        mock_applies.return_value = ["applies"]
        mock_similar.return_value = ["similar"]

        reader = StructureReader(DefGroup, "Group")
        expected_def_group = DefGroup(gram_value="noun", definition="def",
                                      examples=["ex1", "ex2"], categories=["categ1", "categ2"], applies_to=["applies"],
                                      similar=["similar"], notes="notes", usefulness="3")

        with patch.object(StructureReader, "print_msg"):
            group = reader.read()

        self.assertEqual(group, expected_def_group,
                         "\nactual={}\nexpected={}\n\n".format(str(group), str(expected_def_group)))


if __name__ == '__main__':
    unittest.main()
