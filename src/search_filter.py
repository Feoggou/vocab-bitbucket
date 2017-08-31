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


class AppliesToFilter(SearchFilter):
    def __init__(self, value: str):
        SearchFilter.__init__(self, value)

    def __eq__(self, other):
        return self.__dict__ == other.__dict__

    def do(self, word: Word):
        new_def_groups = [d for d in word.def_groups if self.value in d.applies_to]

        word.def_groups = new_def_groups
        return word


class SimilarFilter(SearchFilter):
    def __init__(self, value: str):
        SearchFilter.__init__(self, value)

    def __eq__(self, other):
        return self.__dict__ == other.__dict__

    def do(self, word: Word):
        new_def_groups = [d for d in word.def_groups if self.value in d.similar]

        word.def_groups = new_def_groups
        return word


class UsefulnessFilter(SearchFilter):
    def __init__(self, value: str):
        SearchFilter.__init__(self, value)

    def __eq__(self, other):
        return self.__dict__ == other.__dict__

    def _match(self, usefulness: str):
        if self.value == "-1" or self.value == "0":
            return usefulness == self.value

        return int(usefulness) >= int(self.value)

    def do(self, word: Word):
        # TODO: what if not convertible to int?
        new_def_groups = [d for d in word.def_groups if self._match(d.usefulness)]

        word.def_groups = new_def_groups
        return word


class FrequencyFilter(SearchFilter):
    def __init__(self, value: str):
        SearchFilter.__init__(self, value)

    def __eq__(self, other):
        return self.__dict__ == other.__dict__

    def _match(self, frequency: str):
        if self.value == "-1" or self.value == "0":
            return frequency == self.value

        return int(frequency) >= int(self.value)

    def do(self, word: Word):
        # TODO: what if not convertible to int?
        if not self._match(word.word_info.frequency):
            word.def_groups = []

        return word
