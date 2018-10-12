from vocabulary.utils import utilities
from vocabulary.entries.word import Word


class WordIterator:
    def __next__(self):
        for word_name in utilities.get_vocab_words():
            word = Word.load(word_name)
            yield word
