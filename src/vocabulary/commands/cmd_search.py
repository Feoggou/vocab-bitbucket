from ..commands.command import Command

from ..search.search_filter import *
from ..search.search_method_strategy import SearchMethodStrategy
from ..search.search_in import SearchIn
from ..search.search import Search


class SearchCommand(Command):
    def __init__(self, target: str, opts: dict, search_in: SearchIn):
        Command.__init__(self, target, opts)

        search_method = SearchMethodStrategy(search_in).pick_method_for(target)

        self._filters = self.create_filters(opts)
        self._searcher = Search(target, self._filters, search_method)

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
