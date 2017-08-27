from src.word import Word
from src import config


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

    @staticmethod
    def match(definition: str, word_form: str):
        if word_form not in definition:
            return None

        match_item = definition.replace(word_form, config.COLOR_BOLDRED + word_form + config.COLOR_RESET)
        return match_item

    def _find_matches_in_groups(self, groups):
        matches = []

        if groups is None:
            return matches

        for form in self.word_forms:
            new_matches = [self.match(group.definition, form) for group in groups]
            new_matches = [x for x in new_matches if x is not None]

            matches += new_matches

        return matches
