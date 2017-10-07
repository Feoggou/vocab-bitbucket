from vocabulary.word.word import Word

from vocabulary.groups.def_group import DefGroup
from vocabulary.groups.derived_forms import DerivedForms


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
    def __init__(self, def_groups: list):
        self._def_groups = def_groups

    @staticmethod
    def _matches(gram_value: str, def_group: DefGroup) -> bool:
        # If searching by "vb" (i.e. vt + vi), then find both vt-s and vi-s
        if gram_value == "vb":
            return def_group.gram_value == "vb" or def_group.gram_value == "vt" or def_group.gram_value == "vi"

        # If searching by "vt" or by "vi", find also the generic "vb" (i.e. vt + vi)
        if def_group.gram_value == "vb":
            return gram_value == "vb" or gram_value == "vt" or gram_value == "vi"

        return def_group.gram_value == gram_value

    # TODO: no unit test
    @staticmethod
    def _have(gram_value: str, forms: DerivedForms):
        if gram_value == "vt" or gram_value == "vi":
            return forms.have("verb")

        return forms.have(gram_value)

    def find_matches(self, gram_value: str, forms: DerivedForms=None):
        if self._def_groups is None:
            return None

        new_def_groups = [def_group for def_group in self._def_groups if self._matches(gram_value, def_group)]

        if len(new_def_groups):
            return new_def_groups
        else:
            if forms is not None and self._have(gram_value, forms):
                return self._def_groups
            return []


class GramValueFilter(SearchFilter):
    def __init__(self, value: str):
        SearchFilter.__init__(self, value)

    def do(self, word: Word):
        word.def_groups = self._filter_groups(word.def_groups, word.derived_forms)
        word.idiom_groups = self._filter_groups(word.idiom_groups, word.derived_forms)

        return word

    def _filter_groups(self, groups: list, derived_forms: DerivedForms):
        return DefGroupsMatcher(groups).find_matches(self._value, derived_forms)


class CategFilter(DefGroupFilter):
    def __init__(self, value: str):
        DefGroupFilter.__init__(self, value, lambda def_group: self._value in def_group.categories)


class AppliesToFilter(DefGroupFilter):
    def __init__(self, value: str):
        DefGroupFilter.__init__(self, value, lambda def_group: self._value in def_group.applies_to)


class ParentFilter(DefGroupFilter):
    def __init__(self, value: str):
        DefGroupFilter.__init__(self, value, lambda def_group: self._value in def_group.parents)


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
