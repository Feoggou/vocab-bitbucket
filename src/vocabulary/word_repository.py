from vocabulary.word.iterator import WordIterator
from vocabulary.word.editor import WordEditor
from vocabulary.word.saver import WordSaver


class WordRepository:
    def __iter__(self):
        iterator = WordIterator()
        return iterator

    def rename_parent(self, old_name: str, new_name: str):
        iterator = iter(self)
        saver = WordSaver()

        for word in next(iterator):
            editor = WordEditor(word)

            new_word = editor.rename_parent(old_name, new_name)
            if new_word != word:
                saver.save(new_word)

        return None

    def rename_category(self, old_name: str, new_name: str):
        iterator = iter(self)
        saver = WordSaver()

        for word in next(iterator):
            editor = WordEditor(word)

            new_word = editor.rename_category(old_name, new_name)
            if new_word != word:
                saver.save(new_word)

        return None
