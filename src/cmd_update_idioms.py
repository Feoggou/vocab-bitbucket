from src.command import Command

from src.idiom_group import IdiomGroup
from src.word import Word
from src.structure_reader import StructureReader
from src.word_loader import WordLoader
from src.word_saver import WordSaver


class UpdateIdiomsCommand(Command):

    def __init__(self, root_word):
        self.root_word = root_word

    def create_group(self) -> IdiomGroup:
        print("Adding Idiom group...")

        return StructureReader(IdiomGroup).read()

    def load_word(self) -> Word:
        return WordLoader().load(self.root_word)

    def save_word(self, word: Word):
        WordSaver().save(word)

    def execute(self):
        word = self.load_word()
        group = self.create_group()

        if word.idiom_groups is None:
            word.idiom_groups = [group]
        else:
            word.idiom_groups.append(group)

        self.save_word(word)

        return word
