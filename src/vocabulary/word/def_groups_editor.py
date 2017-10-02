from vocabulary.word.def_group_editor import DefGroupEditor


class DefGroupsEditor:
    def rename_parent(self, groups: list, old_parent: str, new_parent: str):
        editor = DefGroupEditor()

        new_groups = [editor.rename_parent(g, old_parent, new_parent) for g in groups]

        return new_groups
