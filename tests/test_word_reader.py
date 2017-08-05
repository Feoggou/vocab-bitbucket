import unittest
from unittest.mock import patch, call, ANY

from src.structure_reader import StructureReader
from src.list_reader import ListReader
from src.item_reader import ItemReader
from src.word_info import WordInfo
from src.def_group import DefGroup


class WordReaderTest(unittest.TestCase):

    def test_read_word(self):
        """
        Input: an empty word_info and a WordReader()
        Output: The word_info is filled with info
        Expected behavior: must call the 'read' method on each attribute of word_info
        """

        reader = StructureReader(WordInfo)
        expected_word_info = WordInfo()
        expected_word_info.root_word = "happy"
        expected_word_info.origin = ""
        expected_word_info.frequency = 4
        expected_word_info.groups = ["defgroup1", "defgroup2", "defgroup3"]
        expected_word_info.idioms = ["idiom1", "idiom2"]

        with patch.object(ListReader, "read", autospec=True) as mock_read_group:
            mock_read_group.side_effect = [["defgroup1", "defgroup2", "defgroup3"], ["idiom1", "idiom2"]]

            with patch.object(ItemReader, "read", autospec=True) as mock_item:
                mock_item.side_effect = ["happy", "", 4, []]

                result = reader.read()

        self.assertEqual(result, expected_word_info,
                         "\n\nexpected={}\nactual={}\n\n".format(str(expected_word_info), str(result)))

    # TODO: will remove the "idioms attribute - usually has gram value and all the rest.
    def test_readAttribute_idioms(self):
        reader = StructureReader(WordInfo)
        word_info = WordInfo()

        with patch.object(ItemReader, "read", autospec=True) as mock_input:
            mock_input.side_effect = [
                "idiom1", "idiom2", None
            ]
            reader.read_attribute(word_info, "idioms")

        calls = [call(ANY), call(ANY), call(ANY)]

        mock_input.assert_has_calls(calls)

    def test_readattribute_readsListOfGroups(self):
        reader = StructureReader(WordInfo)
        word_info = WordInfo()
        word_info.groups = None

        with patch.object(StructureReader, "read", autospec=True) as mock_read_group:
            mock_read_group.side_effect = ["defgroup1", "defgroup2", "defgroup3", None]

            reader.read_attribute(word_info, "groups")

        calls = [call(ANY), call(ANY), call(ANY)]
        mock_read_group.assert_has_calls(calls)

        self.assertEqual(word_info.groups, ["defgroup1", "defgroup2", "defgroup3"])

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

    def test_readerFor_DefGroups_is_listOfStructureOfDefGroup(self):
        word_info = WordInfo()

        list_reader = word_info.create_reader("groups")

        structure_reader = list_reader.reader
        def_group = structure_reader.Class

        self.assertIsInstance(list_reader, ListReader)
        self.assertIsInstance(structure_reader, StructureReader)
        self.assertIs(def_group, DefGroup)

    def test_whenInputIs_emptyLine_ItemReaderReturns_None(self):
        item_reader = ItemReader("")

        with patch('src.item_reader.input') as mock_input:
            mock_input.return_value = ""

            actual = item_reader.read()

        self.assertEqual(actual, None)


if __name__ == '__main__':
    unittest.main()
