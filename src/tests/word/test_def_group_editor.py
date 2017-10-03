import unittest

from vocabulary.groups.def_group import DefGroup
from vocabulary.word.def_group_editor import DefGroupEditor


class DefGroupEditorTest(unittest.TestCase):
    def test_rename_parents(self):
        in_group = DefGroup(gram_value="verb", definition="mydef", parents=["p1", "p2", "old", "p3"])
        editor = DefGroupEditor()
        what = "parents"

        expected_group = DefGroup(gram_value="verb", definition="mydef", parents=["p1", "p2", "new", "p3"])

        result = editor.rename(what, in_group, "old", "new")

        self.assertEqual(result, expected_group)

    def test_rename_categories(self):
        in_group = DefGroup(gram_value="verb", definition="mydef", categories=["c1", "c2", "old", "c3"])
        editor = DefGroupEditor()
        what = "categories"

        expected_group = DefGroup(gram_value="verb", definition="mydef", categories=["c1", "c2", "new", "c3"])

        result = editor.rename(what, in_group, "old", "new")

        self.assertEqual(result, expected_group)


if __name__ == "__main__":
    unittest.main()
