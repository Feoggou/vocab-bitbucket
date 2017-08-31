from src.word import Word


class SearchFilter:
    def __init__(self, value: str):
        self.value = value

    def do(self, word: Word):
        raise NotImplementedError()


class GramValueFilter(SearchFilter):
    def __init__(self, value: str):
        SearchFilter.__init__(self, value)

    def __eq__(self, other):
        return self.__dict__ == other.__dict__

    def _matches(self, group_gram_value: str):
        if self.value == "vb":
            return group_gram_value == "vt" or group_gram_value == "vi"

        return group_gram_value == self.value

    def do(self, word: Word):
        new_def_groups = [d for d in word.def_groups if self._matches(d.gram_value)]

        word.def_groups = new_def_groups
        return word


class CategFilter(SearchFilter):
    def __init__(self, value: str):
        SearchFilter.__init__(self, value)

    def __eq__(self, other):
        return self.__dict__ == other.__dict__

    def do(self, word: Word):
        new_def_groups = [d for d in word.def_groups if self.value in d.categories]

        word.def_groups = new_def_groups
        return word
