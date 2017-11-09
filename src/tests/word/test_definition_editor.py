import unittest

from vocabulary.entries.definition import Definition
from vocabulary.word.definition_editor import DefinitionEditor


class DefinitionEditorTest(unittest.TestCase):
    def test_rename_parents(self):
        in_group = Definition(gram_value="verb", sense="my-sense", parents=["p1", "p2", "old", "p3"])
        editor = DefinitionEditor()
        what = "parents"

        expected_group = Definition(gram_value="verb", sense="my-sense", parents=["p1", "p2", "new", "p3"])

        result = editor.rename(what, in_group, "old", "new")

        self.assertEqual(result, expected_group)

    def test_rename_domains(self):
        in_group = Definition(gram_value="verb", sense="my-sense", domains=["c1", "c2", "old", "c3"])
        editor = DefinitionEditor()
        what = "domains"

        expected_group = Definition(gram_value="verb", sense="my-sense", domains=["c1", "c2", "new", "c3"])

        result = editor.rename(what, in_group, "old", "new")

        self.assertEqual(result, expected_group)


if __name__ == "__main__":
    unittest.main()
