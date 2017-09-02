from src.word import Word

from src.search_method import SearchMethod


class DefContentMatcher:
    def __init__(self, found_word: Word, search_method: SearchMethod):
        self.word = found_word
        self.search_method = search_method

    def find_matches(self):
        matches = []

        matches += self._find_matches_in_groups(self.word.def_groups)
        matches += self._find_matches_in_groups(self.word.idiom_groups)
        matches += self._find_matches_in_idiom_expression(self.word.idiom_groups)

        return list(set(matches))

    def _find_matches_in_groups(self, groups):
        if groups is None:
            return []

        return self.search_method.find_matches_in_groups(groups)

    def _find_matches_in_idiom_expression(self, groups):
        if groups is None:
            return []

        matches = [self.search_method.match(idiom_group.idiom) for idiom_group in self.word.idiom_groups]
        matches = [x for x in matches if x is not None]
        return matches