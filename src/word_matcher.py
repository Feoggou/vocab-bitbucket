from src.word import Word


class WordMatcher:
    def __init__(self, found_word: Word, word_forms: list):
        self.word = found_word
        self.word_forms = word_forms

    def find_matches(self):
        matches = []

        matches += self._find_matches_in_groups(self.word.def_groups)
        matches += self._find_matches_in_groups(self.word.idiom_groups)
        # TODO: find by idiom name also.

        return list(set(matches))

    def _find_matches_in_groups(self, groups):
        matches = []

        if groups is None:
            return matches

        for form in self.word_forms:
            new_matches = [group.definition for group in groups if form in group.definition]
            matches += new_matches

        return matches
