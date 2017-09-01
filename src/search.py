from src.word_loader import WordLoader
from src.search_result import SearchResult, FoundInWord

from src.word_matcher import DefContentMatcher
from src.search_filter import *
from src.search_method import NoSearchMethod

from src import utilities


class Search:
    def __init__(self, word: str, filters: list, search_method=NoSearchMethod):
        # TODO: word or expression
        self.word = word
        self._filters = filters
        self._search_method = search_method

    def get_filters(self):
        return self._filters

    def apply_filters(self, word: Word):
        for f in self._filters:
            word = f.do(word)

        return word

    def find_matches(self, in_word: Word):
        matches = DefContentMatcher(in_word, self._search_method).find_matches()
        if len(matches) == 0:
            return None
        return matches

    def search_in_word(self, found_word: Word):
        found_word = self.apply_filters(found_word)

        matches = self.find_matches(found_word)
        # TODO: not unit test for this!
        if matches is None:
            return None

        new_item = FoundInWord(found_word.root_word, matches)
        return new_item

    def search_files(self) -> SearchResult:
        results = []

        for f in utilities.get_vocab_words():
            found_word = WordLoader().load(f)

            new_item = self.search_in_word(found_word)
            if new_item is not None:
                results.append(new_item)

        return SearchResult(results)

    def execute(self):
        search_result = self.search_files()

        return search_result
