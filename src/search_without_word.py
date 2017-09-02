from src.search_method import SearchMethod, SearchIn


class SearchWithoutWord(SearchMethod):
    def __init__(self, search_in: SearchIn):
        SearchMethod.__init__(self, "", search_in)

    def match(self, definition: str):
        return definition

    def find_matches_in_groups(self, groups):
        matches = self._search_in.search(self.match, groups)
        return matches

    def find_matches_in_idiom_expression(self, groups):
        matches = self._search_in.search_in_idiom_expression(self.match, groups)
        return matches
