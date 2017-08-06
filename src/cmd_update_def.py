from src.command import Command

from src.def_group import DefGroup
from src.word_data import WordData
from src.structure_reader import StructureReader
from src.word_loader import WordLoader


class UpdateDefCommand(Command):

    def __init__(self, root_word):
        self.root_word = root_word

    def create_group(self) -> DefGroup:
        print("Adding Definition group...")

        return StructureReader(DefGroup).read()

    def load_word_data(self) -> WordData:
        word_loader = WordLoader()
        return word_loader.load(self.root_word)

    def save_word_data(self, json_object: WordData):
        raise NotImplementedError()

    def execute(self):
        group = self.create_group()
        word_data = self.load_word_data()

        if word_data.def_group is None:
            word_data.def_group = [group]
        else:
            word_data.def_group.append(group)

        self.save_word_data(word_data)

        return word_data
