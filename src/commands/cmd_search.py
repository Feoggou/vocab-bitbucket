from src.commands.command import Command
from src.word_loader import WordLoader
from src.search_result import SearchResult, FoundInWord

from src.word_matcher import DefContentMatcher
from src.search_filter import *
from src.search_by_wordforms import SearchByWordForms

from src import utilities


class SearchCommand(Command):
    def __init__(self, word: str, options: dict=None):
        Command.__init__(self, word, options)
        # TODO: word or expression
        self.word = word
        self.results = []

        self._filters = self.create_filters(options)
        self._search_by = SearchByWordForms(word)

    @staticmethod
    def create_filters(options: dict):
        filters = []

        if options is None or len(options) == 0:
            return filters

        for key in options.keys():
            value = options[key]

            all_filters = {
                "gram": GramValueFilter(value),
                "categ": CategFilter(value),
                "categort": CategFilter(value),
                "applies": AppliesToFilter(value),
                "similar": SimilarFilter(value),
                "usefulness": UsefulnessFilter(value),
                "freq": FrequencyFilter(value),
                "frequency": FrequencyFilter(value),
            }

            if key not in all_filters.keys():
                print("Bad option. Available are:\n", str(all_filters.keys()))

            # TODO: if wrong key?
            filters.append(all_filters[key])

        return filters

    def get_filters(self):
        return self._filters

    def apply_filters(self, word: Word):
        for f in self._filters:
            word = f.do(word)

        return word

    def find_matches(self, in_word: Word, what):
        matches = DefContentMatcher(in_word, what, self._search_by).find_matches()
        if len(matches) == 0:
            return None
        return matches

    def search_in_word(self, found_word: Word, what):
        found_word = self.apply_filters(found_word)

        matches = self.find_matches(found_word, what)
        # TODO: not unit test for this!
        if matches is None:
            return None

        new_item = FoundInWord(found_word.root_word, matches)
        return new_item

    def search_files(self, what) -> SearchResult:
        results = []

        for f in utilities.get_vocab_words():
            found_word = WordLoader().load(f)

            new_item = self.search_in_word(found_word, what)
            if new_item is not None:
                results.append(new_item)

        return SearchResult(results)

    def execute(self):
        what = self._search_by.what_to_search_for()

        search_result = self.search_files(what)

        return search_result
