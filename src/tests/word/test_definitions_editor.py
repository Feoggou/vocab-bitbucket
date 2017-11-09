import unittest
from unittest.mock import patch

from vocabulary.word.definitions_editor import DefinitionsEditor
from vocabulary.word.definition_editor import DefinitionEditor


class DefinitionsEditorTest(unittest.TestCase):
    def test_editor(self):
        definitions = ["in_definition1", "in_definition2", "in_definition3"]
        editor = DefinitionsEditor()
        what = "parents"

        expected_definitions = ["out_definition1", "out_definition2", "out_definition3"]

        with patch.object(DefinitionEditor, "rename", autospec=True) as mock_rename:
            mock_rename.side_effect = expected_definitions

            result = editor.rename(what, definitions, "old_name", "new_name")

        self.assertEqual(result, expected_definitions)

    def test_editor_whenDefinitions_isNone(self):
        definitions = None
        editor = DefinitionsEditor()
        what = "parents"

        result = editor.rename(what, definitions, "old_name", "new_name")

        self.assertEqual(result, None)


if __name__ == "__main__":
    unittest.main()
