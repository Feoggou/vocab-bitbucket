import os

from src.command import Command
from src.word_loader import WordLoader
from src.search_result import SearchResult

from src.word_not_found import WordNotFoundError

from src import config


class SearchCommand(Command):
    def __init__(self, word: str):
        # TODO: word or expression
        self.word = word

    def match_word(self, found_word, word_forms: list) -> list:
        matches = []

        for form in word_forms:
            if found_word.def_groups is not None:
                for def_group in found_word.def_groups:
                    if form in def_group.definition:
                        matches.append(def_group.definition)

            if found_word.idiom_groups is not None:
                for idiom_group in found_word.idiom_groups:
                    if form in idiom_group.definition:
                        matches.append(idiom_group.definition)

            # TODO: find by idiom name also.

        return list(set(matches))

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

    def search_files(self, word_forms: list) -> SearchResult:
        results = []

        for f in self.get_vocab_words():
            found_word = WordLoader().load(f)

            matches = self.match_word(found_word, word_forms)
            if len(matches):
                results += matches

        return SearchResult(results)

    def execute(self):
        word_forms = self.extract_word_forms()

        if word_forms is None:
            raise WordNotFoundError(self.word)

        search_result = self.search_files(word_forms)

        return search_result
