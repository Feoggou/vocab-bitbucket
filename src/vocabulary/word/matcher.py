from .word import Word

from ..search.method import SearchMethod


# TODO: REVIEW
class DefinitionContentMatcher:
    def __init__(self, found_word: Word, search_method: SearchMethod):
        self._word = found_word
        self._search_method = search_method

    def find_matches(self):
        matches = []

        matches += self._find_matches_in_groups(self._word.definitions)
        matches += self._find_matches_in_groups(self._word.idiom_groups)
        matches += self._find_matches_in_idiom_expression(self._word.idiom_groups)

        return list(set(matches))

    def _find_matches_in_groups(self, groups):
        if groups is None:
            return []

        return self._search_method.find_matches_in_groups(groups)

    def _find_matches_in_idiom_expression(self, groups):
        if groups is None:
            return []

        return self._search_method.find_matches_in_idiom_expression(groups)
