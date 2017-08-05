import unittest
from unittest.mock import patch

from src.structure_reader import StructureReader
from src.list_reader import ListReader
from src.item_reader import ItemReader
from src.def_group import DefGroup


class DefGroupReaderTest(unittest.TestCase):

    def test_readAttribute_defGroup(self):
        reader = StructureReader(DefGroup, "Group")
        expected_def_group = DefGroup(gram_values=["gvalues"], word_forms=["wordforms"], definition="def",
                                      examples=["ex"], categories=["categ"], applies_to=["applies"],
                                      similar=["similar"], notes="notes", usefulness=3)

        with patch.object(StructureReader, "print_msg"):
            # TODO: consider renaming "groups" -> "definitions"
            with patch.object(ListReader, "read", autospec=True) as mock_list:
                mock_list.side_effect = [
                    ["gvalues"], ["wordforms"], ["ex"], ["categ"], ["applies"], ["similar"]
                ]

                with patch.object(ItemReader, "read", autospec=True) as mock_item:
                    mock_item.side_effect = [
                        "def", "notes", 3
                    ]
                    group = reader.read()

        self.assertEqual(group, expected_def_group,
                         "\nactual={}\nexpected={}\n\n".format(str(group), str(expected_def_group)))


if __name__ == '__main__':
    unittest.main()
