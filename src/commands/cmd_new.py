from src.commands.command import Command
from src.reader.structure_reader import StructureReader
from src.groups.word_info import WordInfo
from src.groups.word_forms import WordForms
from src.word_saver import WordSaver

from src.word import Word


class NewCommand(Command):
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
