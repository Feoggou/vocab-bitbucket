from vocabulary.utils import utilities
from vocabulary.domain.word import Word


# TODO: refactor & test
class WordIterator:
    def __next__(self):
        for word_name in utilities.get_vocab_words():
            word = Word.load(word_name)
            yield word
