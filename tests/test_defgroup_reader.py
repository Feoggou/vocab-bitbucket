import unittest
from unittest.mock import patch

from src.structure_reader import StructureReader
from src.list_reader import ListReader
from src.line_list_reader import LineListReader
from src.item_reader import ItemReader
from src.def_group import DefGroup


class DefGroupReaderTest(unittest.TestCase):

    def test_readAttribute_defGroup(self):
        reader = StructureReader(DefGroup, "Group")
        expected_def_group = DefGroup(gram_value="gvalue", definition="def",
                                      examples=["ex1", "ex2"], categories=["categ1", "categ2"], applies_to=["applies"],
                                      similar=["similar"], notes="notes", usefulness=3)

        with patch.object(StructureReader, "print_msg"):
            # TODO: consider renaming "groups" -> "definitions"
            with patch.object(LineListReader, "read", autospec=True) as mock_list:
                mock_list.side_effect = [
                    ["categ1", "categ2"], ["applies"], ["similar"]
                ]

                with patch.object(ListReader, "read", autospec=True) as mock_list:
                    mock_list.side_effect = [
                        ["ex1", "ex2"]
                    ]

                    with patch.object(ItemReader, "read", autospec=True) as mock_item:
                        mock_item.side_effect = [
                            "gvalue", "def", "notes", 3
                        ]
                        group = reader.read()

        self.assertEqual(group, expected_def_group,
                         "\nactual={}\nexpected={}\n\n".format(str(group), str(expected_def_group)))


if __name__ == '__main__':
    unittest.main()
