from vocabulary.word.iterator import WordIterator


class WordRepository:
    def __iter__(self):
        iterator = WordIterator()
        return iterator

    def rename(self, what: str, old_name: str, new_name: str):
        iterator = iter(self)

        for word in next(iterator):

            new_word = word.rename_tags(what, old_name, new_name)
            if new_word != word:
                new_word.save()

        return None


