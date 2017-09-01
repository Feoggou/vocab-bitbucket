from src.word import Word
from src import config


class DefContentMatcher:
    def __init__(self, found_word: Word, word_forms: list, search_by):
        self.word = found_word
        self.word_forms = word_forms
        self.search_by = search_by

    def find_matches(self):
        matches = []

        matches += self._find_matches_in_groups(self.word.def_groups)
        matches += self._find_matches_in_groups(self.word.idiom_groups)
        # TODO: find by idiom name also.

        return list(set(matches))

    def _find_matches_in_groups(self, groups):
        if groups is None:
            return []

        return self.search_by.find_matches_in_groups(self.word_forms, groups)
