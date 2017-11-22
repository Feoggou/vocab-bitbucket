from vocabulary.word.iterator import WordIterator
from vocabulary.word.editor import WordEditor
from vocabulary.word.file import WordFile
from vocabulary.word.word import Word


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

    def load(self, word_name: str) -> Word:
        json_object = WordFile(word_name).read()

        return Word.from_json(json_object)
