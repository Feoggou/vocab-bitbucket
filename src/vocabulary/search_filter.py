from .word import Word
from .groups.def_group import DefGroup
from .groups.derived_forms import DerivedForms


class SearchFilter:
    def __init__(self, value: str):
        self._value = value

    def __eq__(self, other):
        return self._value == other._value and type(self) == type(other)

    def do(self, word: Word):
        raise NotImplementedError()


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


class DefGroupsMatcher:
    def __init__(self, gram_value: str, def_groups: list):
        self._value = gram_value
        self._def_groups = def_groups

    def _matches(self, def_group: DefGroup) -> bool:
        # If searching by "vb" (i.e. vt + vi), then find both vt-s and vi-s
        if self._value == "vb":
            return def_group.gram_value == "vb" or def_group.gram_value == "vt" or def_group.gram_value == "vi"

        # If searching by "vt" or by "vi", find also the generic "vb" (i.e. vt + vi)
        if def_group.gram_value == "vb":
            return self._value == "vb" or self._value == "vt" or self._value == "vi"

        return def_group.gram_value == self._value

    def find_matches(self, forms: DerivedForms=None):
        if self._def_groups is None:
            return None

        new_def_groups = [d for d in self._def_groups if self._matches(d)]

        if len(new_def_groups):
            return new_def_groups
        else:
            if forms is not None and forms.have(self._value):
                return self._def_groups
            return []


class GramValueFilter(SearchFilter):
    def __init__(self, value: str):
        SearchFilter.__init__(self, value)

    def do(self, word: Word):
        word.def_groups = DefGroupsMatcher(self._value, word.def_groups).find_matches(word.derived_forms)
        word.idiom_groups = DefGroupsMatcher(self._value, word.idiom_groups).find_matches(word.derived_forms)

        return word


class CategFilter(DefGroupFilter):
    def __init__(self, value: str):
        DefGroupFilter.__init__(self, value, lambda def_group: self._value in def_group.categories)


class AppliesToFilter(DefGroupFilter):
    def __init__(self, value: str):
        DefGroupFilter.__init__(self, value, lambda def_group: self._value in def_group.applies_to)


class SimilarFilter(DefGroupFilter):
    def __init__(self, value: str):
        DefGroupFilter.__init__(self, value, lambda def_group: self._value in def_group.similar)


class UsefulnessFilter(DefGroupFilter):
    def __init__(self, value: str):
        DefGroupFilter.__init__(self, value, self._matches)

    def _matches(self, def_group: DefGroup):
        if self._value == "-1" or self._value == "0":
            return def_group.usefulness == self._value

        # TODO: what if not convertible to int?
        return int(def_group.usefulness) >= int(self._value)


class FrequencyFilter(SearchFilter):
    def __init__(self, value: str):
        SearchFilter.__init__(self, value)

    def __eq__(self, other):
        return self.__dict__ == other.__dict__

    def _match(self, frequency: str):
        if self._value == "-1" or self._value == "0":
            return frequency == self._value

        return int(frequency) >= int(self._value)

    def do(self, word: Word):
        # TODO: what if not convertible to int?
        if not self._match(word.word_info.frequency):
            word.def_groups = []

        return word
