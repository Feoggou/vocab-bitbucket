import os

from src.command import Command
from src.word_loader import WordLoader
from src.word_forms import WordForms

from src.word_not_found import WordNotFoundError

from src import config


class SearchCommand(Command):
    def __init__(self, word: str):
        # TODO: word or expression
        self.word = word

    def match_word(self, found_word, word_forms: list) -> list:
        match = []

        for form in word_forms:
            if found_word.def_groups is not None:
                for def_group in found_word.def_groups:
                    if form in def_group.definition:
                        match.append(def_group.definition)

        return list(set(match))

    @staticmethod
    def get_vocab_words() -> list:
        return sorted([x.replace(".word", "") for x in os.listdir(config.OUTPUT_JSON_DIR) if x.endswith(".word")])

    def extract_word_forms(self) -> list:
        found_words = self.get_vocab_words()

        for f in found_words:
            word = WordLoader().load(f)

            # TODO: In the future, perhaps we want to take the word forms from ALL vocab files,
            #       not only from the first match. We might also need a better way than "brute force"
            word_forms = word.word_forms.get()
            if self.word in word_forms:
                return list(set(word_forms))

    def search_files(self, word_forms: list) -> list:
        results = []

        for f in self.get_vocab_words():
            found_word = WordLoader().load(f)

            match = self.match_word(found_word, word_forms)
            if len(match):
                results += match

        return results

    def execute(self):
        word_forms = self.extract_word_forms()

        if word_forms is None:
            raise WordNotFoundError(self.word)

        results = self.search_files(word_forms)

        return results
