from vocabulary.word.word import Word
from vocabulary.word.def_groups_editor import DefGroupsEditor


class WordEditor:
    def __init__(self, word: Word):
        self.word = word

    def rename_parent(self, old_name: str, new_name: str):
        editor = DefGroupsEditor()

        self.word.def_groups = editor.rename_parent(self.word.def_groups, old_name, new_name)
        self.word.idiom_groups = editor.rename_parent(self.word.idiom_groups, old_name, new_name)

        return self.word
