from vocabulary.word.definition_editor import DefinitionEditor


class DefinitionsEditor:
    def rename(self, what: str, entries: list, old_parent: str, new_parent: str):
        if entries is None:
            return None

        editor = DefinitionEditor()

        new_entries = [editor.rename(what, g, old_parent, new_parent) for g in entries]

        return new_entries
