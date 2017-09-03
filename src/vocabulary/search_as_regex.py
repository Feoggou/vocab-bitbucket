import re

from .search_method import SearchMethod, SearchIn


class SearchAsRegex(SearchMethod):
    def __init__(self, expression: str, search_in: SearchIn):
        SearchMethod.__init__(self, expression, search_in)
        self._pattern = re.compile('(' + self._what + ')')

    def match(self, definition: str):
        definition = definition.lower()

        match = self._pattern.search(definition)
        if match is None:
            return None

        match_item = re.sub(self._pattern, self._colored(r'\1'), definition)
        return match_item

    def find_matches_in_groups(self, groups):
        matches = self._search_in.search(self.match, groups)
        return matches

    def find_matches_in_idiom_expression(self, groups):
        matches = self._search_in.search_in_idiom_expression(self.match, groups)
        return matches
