from vocabulary import utilities

from vocabulary.word.loader import WordLoader


class WordIterator:
    def __next__(self):
        for word_name in utilities.get_vocab_words():
            word = WordLoader().load(word_name)
            yield word
