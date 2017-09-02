from src import config

from src.search_in import SearchIn


class SearchMethod:
    def __init__(self, what, search_in: SearchIn):
        self._what = what
        self._search_in = search_in

    def match(self, definition: str):
        raise NotImplementedError()

    @property
    def what(self):
        return self._what

    # TODO: move to utilities
    @staticmethod
    def _colored(text: str):
        return config.COLOR_BOLDRED + text + config.COLOR_RESET

    def find_matches_in_groups(self, groups):
        raise NotImplementedError()

    def find_matches_in_idiom_expression(self, groups):
        raise NotImplementedError()


class NoSearchMethod(SearchMethod):
    def find_matches_in_groups(self, groups):
        return None

    def find_matches_in_idiom_expression(self, groups):
        return None

    def match(self, definition: str):
        return None
