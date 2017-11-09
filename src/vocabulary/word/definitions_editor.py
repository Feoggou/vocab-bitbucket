from vocabulary.word.definition_editor import DefinitionEditor


class DefinitionsEditor:
    def rename(self, what: str, groups: list, old_parent: str, new_parent: str):
        if groups is None:
            return None

        editor = DefinitionEditor()

        new_groups = [editor.rename(what, g, old_parent, new_parent) for g in groups]

        return new_groups
