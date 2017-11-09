from ..entries.word_info import WordInfo
from ..entries.derived_forms import DerivedForms


class Word:
    def __init__(self, name: str, word_info: WordInfo=None, derived_forms: DerivedForms=None,
                 definitions: list=None, idioms: list=None):
        self._word_name = name
        self.word_info = word_info
        self.derived_forms = derived_forms
        self.definitions = definitions
        self.idioms = idioms

    def __eq__(self, other):
        return other is not None and self.__dict__ == other.__dict__

    def __str__(self):
        return str(self.__dict__)

    @property
    def word_name(self):
        return self._word_name
