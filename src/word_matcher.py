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

        if self.word.idiom_groups is not None:
            new_matches = [self.search_method.match(idiom_group.idiom) for idiom_group in self.word.idiom_groups]
            new_matches = [x for x in new_matches if x is not None]
            matches += new_matches

        return list(set(matches))

    def _find_matches_in_groups(self, groups):
        if groups is None:
            return []

        return self.search_method.find_matches_in_groups(groups)
