from ..groups.word_info import WordInfo
from ..groups.derived_forms import DerivedForms


class Word:
    def __init__(self, name: str, word_info: WordInfo=None, derived_forms: DerivedForms=None,
                 definitions: list=None, idiom_groups: list=None):
        self._word_name = name
        self.word_info = word_info
        self.derived_forms = derived_forms
        self.definitions = definitions
        self.idiom_groups = idiom_groups

    def __eq__(self, other):
        return other is not None and self.__dict__ == other.__dict__

    def __str__(self):
        return str(self.__dict__)

    @property
    def word_name(self):
        return self._word_name
