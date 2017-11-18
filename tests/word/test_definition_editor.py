import unittest

from vocabulary.entries.definition import Definition
from vocabulary.word.definition_editor import DefinitionEditor


class DefinitionEditorTest(unittest.TestCase):
    def test_rename_parents(self):
        in_definition = Definition(gram_value="verb", explanations=["my-explanation"], parents=["p1", "p2", "old", "p3"])
        editor = DefinitionEditor()
        what = "parents"

        expected_definition = Definition(gram_value="verb", explanations=["my-explanation"], parents=["p1", "p2", "new", "p3"])

        result = editor.rename(what, in_definition, "old", "new")

        self.assertEqual(result, expected_definition)

    def test_rename_domains(self):
        in_definition = Definition(gram_value="verb", explanations=["my-explanation"], domains=["c1", "c2", "old", "c3"])
        editor = DefinitionEditor()
        what = "domains"

        expected_definition = Definition(gram_value="verb", explanations=["my-explanation"], domains=["c1", "c2", "new", "c3"])

        result = editor.rename(what, in_definition, "old", "new")

        self.assertEqual(result, expected_definition)


if __name__ == "__main__":
    unittest.main()
