from src.word import Word


class WordMatcher:
    def __init__(self, found_word: Word, word_forms: list):
        self.word = found_word
        self.word_forms = word_forms

    def find_matches(self):
        matches = []

        for form in self.word_forms:
            if self.word.def_groups is not None:
                for def_group in self.word.def_groups:
                    if form in def_group.definition:
                        matches.append(def_group.definition)

            if self.word.idiom_groups is not None:
                for idiom_group in self.word.idiom_groups:
                    if form in idiom_group.definition:
                        matches.append(idiom_group.definition)

                        # TODO: find by idiom name also.

        return list(set(matches))
