from vocabulary.word.word import Word

from vocabulary.search.filter.filter import SearchFilter


class DefGroupFilter(SearchFilter):
    def __init__(self, value: str, condition):
        SearchFilter.__init__(self, value)
        self._condition = condition

    def do(self, word: Word):
        if word.def_groups is not None:
            new_def_groups = [d for d in word.def_groups if self._condition(d)]
            word.def_groups = new_def_groups
        if word.idiom_groups is not None:
            new_idiom_groups = [d for d in word.idiom_groups if self._condition(d)]
            word.idiom_groups = new_idiom_groups

        return word
