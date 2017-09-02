import re

from src.search_method import SearchMethod, SearchIn


class SearchAsRegex(SearchMethod):
    def __init__(self, expression: str, search_in: SearchIn):
        SearchMethod.__init__(self, expression, search_in)
        self._pattern = re.compile('(' + self._what + ')')

    def match(self, definition: str):
        match = self._pattern.search(definition)
        if match is None:
            return None

        match_item = re.sub(self._pattern, self._colored(r'\1'), definition)
        return match_item

    def find_matches_in_groups(self, groups):
        # TODO: how do you test this method?
        matches = [self.match(group.definition) for group in groups]
        # matches = list(filter(lambda x: x is not None, matches))
        matches = [x for x in matches if x is not None]

        return matches

    def find_matches_in_idiom_expression(self, groups):
        matches = [self.match(group.idiom) for group in groups]
        matches = [x for x in matches if x is not None]

        return matches
