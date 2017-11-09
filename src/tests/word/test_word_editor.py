import unittest
from unittest.mock import patch, call

from vocabulary.word.editor import WordEditor, Word
from vocabulary.word.definitions_editor import DefinitionsEditor


class WordEditorTest(unittest.TestCase):
    def test_editor(self):
        word = Word("word1", definitions="old_definitions", idiom_groups="old_idiom_groups")
        what = "parents"
        expected_groups = ["new_definitions", "new_idiom_groups"]
        editor = WordEditor(word)

        with patch.object(DefinitionsEditor, "rename") as mock_editor:
            mock_editor.side_effect = expected_groups
            editor.rename(what, "old_parent_name", "new_parent_name")

        mock_editor.assert_has_calls([
            call(what, "old_definitions", "old_parent_name", "new_parent_name"),
            call(what, "old_idiom_groups", "old_parent_name", "new_parent_name")
        ])

    def test_editor_usesACopyOfWord(self):
        word = Word("wordname")

        editor = WordEditor(word)

        self.assertIsNot(editor.word, word)

if __name__ == "__main__":
    unittest.main()
