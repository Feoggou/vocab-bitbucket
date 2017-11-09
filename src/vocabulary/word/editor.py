import copy

from vocabulary.word.word import Word
from vocabulary.word.definitions_editor import DefinitionsEditor


# TODO: REVIEW
class WordEditor:
    def __init__(self, word: Word):
        # TODO: rename self.word -> self._word
        self.word = copy.deepcopy(word)

    def rename(self, what: str, old_name: str, new_name: str):
        editor = DefinitionsEditor()

        self.word.definitions = editor.rename(what, self.word.definitions, old_name, new_name)
        self.word.idiom_groups = editor.rename(what, self.word.idiom_groups, old_name, new_name)

        return self.word
