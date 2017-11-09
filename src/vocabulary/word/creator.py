from ..groups.word_info import WordInfo
from ..groups.derived_forms import DerivedForms
from vocabulary.groups.definition import Definition
from ..groups.idiom_group import IdiomGroup

from .saver import WordSaver
from .word import Word

from vocabulary.utilities import Printer


class WordCreator:
    def __init__(self, root_word: str):
        self._root_word = root_word

    def _read_specific_details(self, word):
        raise NotImplementedError()

    def _read_details(self):
        word = Word(self._root_word)

        self._read_specific_details(word)

        word.word_info = WordInfo.read()

        Printer.output_message("Derived Forms...")
        word.derived_forms = DerivedForms.read()

        return word

    def _save_json(self, word: Word):
        # TODO: I want to save root_word in the json file also
        saver = WordSaver()
        saver.save(word)

    def execute(self):
        word = self._read_details()
        self._save_json(word)

        return word


class DefinitionCreator(WordCreator):
    def __init__(self, root_word: str):
        WordCreator.__init__(self, root_word)

    def _read_specific_details(self, word: Word):
        Printer.output_message("\nAdding Definition...\n")
        word.definitions = [Definition.read()]


class WordIdiomCreator(WordCreator):
    def __init__(self, root_word: str):
        WordCreator.__init__(self, root_word)

    def _read_specific_details(self, word: Word):
        Printer.output_message("\nAdding Idiom...")
        word.idiom_groups = [IdiomGroup.read()]


class BareWordCreator(WordCreator):
    def __init__(self, root_word: str):
        WordCreator.__init__(self, root_word)

    def _read_specific_details(self, word: Word):
        pass
