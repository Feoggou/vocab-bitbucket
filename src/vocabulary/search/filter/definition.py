from vocabulary.word.word import Word

from vocabulary.search.filter.filter import SearchFilter


class DefinitionFilter(SearchFilter):
    def __init__(self, value: str, condition):
        SearchFilter.__init__(self, value)
        self._condition = condition

    def do(self, word: Word):
        word.definitions = self._filter_groups(word.definitions)
        word.idioms = self._filter_groups(word.idioms)

        return word

    def _filter_groups(self, groups: list):
        if groups is None:
            return None

        new_groups = [d for d in groups if self._condition(d)]
        return new_groups
