import re

from .search_method import SearchMethod, SearchIn


class SearchAsExpression(SearchMethod):
    def __init__(self, expression: str, search_in: SearchIn):
        SearchMethod.__init__(self, expression, search_in)

    def match(self, definition: str):
        definition = definition.lower()

        pattern = re.compile(r'\b' + self._what + r'\b')
        match = pattern.search(definition)
        if match is None:
            return None

        match_item = re.sub(pattern, self._colored(self._what), definition)
        return match_item

    def find_matches_in_groups(self, groups):
        matches = self._search_in.search(self.match, groups)
        return matches

    def find_matches_in_idiom_expression(self, groups):
        matches = self._search_in.search_in_idiom_expression(self.match, groups)
        return matches
