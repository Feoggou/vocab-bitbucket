from src.reader.structure_reader import StructureReader
from src.groups.word_info import WordInfo
from src.groups.word_forms import WordForms
from src.word_saver import WordSaver
from src.groups.def_group import DefGroup
from src.groups.idiom_group import IdiomGroup

from src.word import Word


class WordCreator:
    def __init__(self, root_word: str):
        self.root_word = root_word

    def _read_details(self, word):
        raise NotImplementedError()

    def read_details(self):
        word = Word(self.root_word)

        word.word_info = StructureReader(WordInfo).read()
        self._read_details(word)

        print("Word Forms...")
        word.word_forms = StructureReader(WordForms).read()

        return word

    def save_json(self, word: Word):
        # TODO: I want to save root_word in the json file also
        saver = WordSaver()
        saver.save(word)

    def execute(self):
        word = self.read_details()
        self.save_json(word)

        return word


class WordDefCreator(WordCreator):
    def __init__(self, root_word: str):
        WordCreator.__init__(self, root_word)

    def _read_details(self, word: Word):
        print("\nAdding Definition...\n")

        word.def_groups = [StructureReader(DefGroup).read()]


class WordIdiomCreator(WordCreator):
    def __init__(self, root_word: str):
        WordCreator.__init__(self, root_word)

    def _read_details(self, word: Word):
        print("\nAdding Idiom...")

        word.idiom_groups = [StructureReader(IdiomGroup).read()]


class BareWordCreator(WordCreator):
    def __init__(self, root_word: str):
        WordCreator.__init__(self, root_word)

    def _read_details(self, word: Word):
        pass
