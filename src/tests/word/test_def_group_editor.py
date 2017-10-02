import unittest
from unittest.mock import patch

from vocabulary.groups.def_group import DefGroup
from vocabulary.word.def_group_editor import DefGroupEditor


class DefGroupsEditorTest(unittest.TestCase):
    def test_editor(self):
        in_group = DefGroup(gram_value="verb", definition="mydef", parent=["p1", "p2", "old", "p3"])
        editor = DefGroupEditor()

        expected_group = DefGroup(gram_value="verb", definition="mydef", parent=["p1", "p2", "new", "p3"])

        result = editor.rename_parent(in_group, "old", "new")

        self.assertEqual(result, expected_group)


if __name__ == "__main__":
    unittest.main()
