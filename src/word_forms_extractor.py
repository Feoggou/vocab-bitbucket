from src.word_loader import WordLoader

from src import utilities


class WordFormsExtractor:
    def __init__(self, word_name: str):
        self.word_name = word_name

    def extract(self):
        found_words = utilities.get_vocab_words()

        for f in found_words:
            word = WordLoader().load(f)

            # TODO: In the future, perhaps we want to take the word forms from ALL vocab files,
            #       not only from the first match. We might also need a better way than "brute force"
            word_forms = word.word_forms.get()
            if self.word_name in word_forms:
                return list(set(word_forms))
