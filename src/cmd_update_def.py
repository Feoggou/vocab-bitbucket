from src.command import Command

from src.def_group import DefGroup
from src.word import Word
from src.structure_reader import StructureReader
from src.word_loader import WordLoader
from src.word_saver import WordSaver


class UpdateDefCommand(Command):

    def __init__(self, root_word):
        self.root_word = root_word

    def create_group(self) -> DefGroup:
        print("Adding Definition group...")

        return StructureReader(DefGroup).read()

    def load_word(self) -> Word:
        return WordLoader().load(self.root_word)

    def save_word(self, word: Word):
        WordSaver().save(word)

    def execute(self):
        word = self.load_word()
        group = self.create_group()

        if word.def_groups is None:
            word.def_groups = [group]
        else:
            word.def_groups.append(group)

        self.save_word(word)

        return word
