import unittest
from unittest.mock import patch, call

from src.word_reader import WordReader, GroupReader
from src.item_reader import ItemReader
from src.word_info import WordInfo


class WordReaderTest(unittest.TestCase):

    def test_read_word(self):
        reader = WordReader()
        word_info = WordInfo()
        word_info.word = "happy"
        word_info.origin = ""
        word_info.frequency = 4
        word_info.groups = []
        word_info.idioms = []

        with patch.object(GroupReader, "read") as mock_read_group:
            mock_read_group.return_value = []

            with patch.object(ItemReader, "read_input") as mock_input:
                mock_input.side_effect = ["happy", "", 4, []]

                result = reader.read()

        calls = [
            call("Word name: "), call("Origin: "), call("Frequency: "), 
            call("Adding idioms... ")
        ]

        mock_read_group.assert_called_once_with("Adding definition group... ")
        mock_input.assert_has_calls(calls)
        self.assertEqual(result, word_info)

    def test_readAttribute_groups_ofWord(self):
        reader = WordReader()
        word_info = WordInfo()

        # TODO: consider renaming "groups" -> "definitions"
        with patch.object(ItemReader, "read_input") as mock_input:
            mock_input.side_effect = [
                ["gvalues"], ["wordforms"], "def", ["ex"], ["categ"], ["applies"], ["similar"], "notes", "usefulness"
            ]
            reader.read_attribute(word_info, "groups")

        calls = [
            # TODO: "gram values" _> "gram value" and move "word forms" above.
            call("Grammatical values... "), call("Word Forms... "), call("Definition: "), call("Examples... "),
            call("Categories..."), call("Applies to... "), call("Similar words (e.g. synonyms)... "),
            call("Have any notes? "),
            call("How much useful do you think this def will be?\n"
                 "-1 - I'm clueless\n"
                 "0 - useless\n"
                 "1 - might fit somewhere\n"
                 "2 - I could use it\n"
                 "3 - I would like to use it\n"
                 "4 - I should use this.\n"
                 "5 - I must use this.\n"
                 "\n")
        ]

        mock_input.assert_has_calls(calls)


if __name__ == '__main__':
    unittest.main()
