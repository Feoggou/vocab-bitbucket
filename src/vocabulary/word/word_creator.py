from ..reader.structure_reader import StructureReader

from ..groups.word_info import WordInfo
from ..groups.derived_forms import DerivedForms
from ..groups.def_group import DefGroup
from ..groups.idiom_group import IdiomGroup

from .word_saver import WordSaver
from .word import Word


class WordCreator:
    def __init__(self, root_word: str):
        self._root_word = root_word

    def _read_specific_details(self, word):
        raise NotImplementedError()

    def _read_details(self):
        word = Word(self._root_word)

        self._read_specific_details(word)

        word.word_info = StructureReader(WordInfo).read()

        print("Derived Forms...")
        word.derived_forms = StructureReader(DerivedForms).read()

        return word

    def _save_json(self, word: Word):
        # TODO: I want to save root_word in the json file also
        saver = WordSaver()
        saver.save(word)

    def execute(self):
        word = self._read_details()
        self._save_json(word)

        return word


class WordDefCreator(WordCreator):
    def __init__(self, root_word: str):
        WordCreator.__init__(self, root_word)

    def _read_specific_details(self, word: Word):
        print("\nAdding Definition...\n")

        word.def_groups = [StructureReader(DefGroup).read()]


class WordIdiomCreator(WordCreator):
    def __init__(self, root_word: str):
        WordCreator.__init__(self, root_word)

    def _read_specific_details(self, word: Word):
        print("\nAdding Idiom...")

        word.idiom_groups = [StructureReader(IdiomGroup).read()]


class BareWordCreator(WordCreator):
    def __init__(self, root_word: str):
        WordCreator.__init__(self, root_word)

    def _read_specific_details(self, word: Word):
        pass
