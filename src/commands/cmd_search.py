from src.commands.command import Command
from src.search_filter import *
from src.search_by_wordforms import SearchByWordForms
from src.search_method import NoSearchMethod

from src.search import Search


class SearchCommand(Command):
    # TODO: the "search_method" parameter must be removed from here.
    def __init__(self, word: str, options: dict=None, search_method=NoSearchMethod):
        Command.__init__(self, word, options)
        # TODO: word or expression
        self.word = word

        # TODO: search method must be computed based on 'word' -- if it's word or expression
        search_method = self._create_search_method(word)

        self._filters = self.create_filters(options)
        self._searcher = Search(word, self._filters, search_method)

    @staticmethod
    def _create_search_method(word: str):
        return SearchByWordForms(word)

    def get_filters(self):
        return self._filters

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

    def execute(self):
        return self._searcher.execute()
