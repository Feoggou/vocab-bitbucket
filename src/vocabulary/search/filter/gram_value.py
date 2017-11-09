from vocabulary.search.filter.definitions_matcher import DefinitionsMatcher
from vocabulary.search.filter.filter import SearchFilter

from vocabulary.word.word import Word
from vocabulary.groups.derived_forms import DerivedForms


class GramValueFilter(SearchFilter):
    def __init__(self, value: str):
        SearchFilter.__init__(self, value)

    def do(self, word: Word):
        word.definitions = self._filter_groups(word.definitions, word.derived_forms)
        word.idiom_groups = self._filter_groups(word.idiom_groups, word.derived_forms)

        return word

    def _filter_groups(self, groups: list, derived_forms: DerivedForms):
        return DefinitionsMatcher(groups).find_matches(self._value, derived_forms)
