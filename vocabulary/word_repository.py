from vocabulary.word.iterator import WordIterator
from vocabulary.word.editor import WordEditor
from vocabulary.word.file import WordFile
from vocabulary.word.word import Word

from vocabulary import config

import os


class WordRepository:
    def __iter__(self):
        iterator = WordIterator()
        return iterator

    def rename(self, what: str, old_name: str, new_name: str):
        iterator = iter(self)

        for word in next(iterator):
            editor = WordEditor(word)

            new_word = editor.rename(what, old_name, new_name)
            if new_word != word:
                new_word.save()

        return None


