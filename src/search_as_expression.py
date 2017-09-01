from src.search_method import SearchMethod


class SearchAsExpression(SearchMethod):
    def __init__(self, expression: str):
        SearchMethod.__init__(self, expression)

    def _match(self, definition: str):
        if self._what not in definition:
            return None

        match_item = definition.replace(self._what, self._colored(self._what))
        return match_item

    def find_matches_in_groups(self, groups):
        # TODO: how do you test this method?
        matches = [self._match(group.definition, self._word_name) for group in groups]
        # matches = list(filter(lambda x: x is not None, matches))
        matches = [x for x in matches if x is not None]

        return matches
