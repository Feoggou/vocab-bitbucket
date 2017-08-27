from src.commands.command import Command
from src.word_creator import WordIdiomCreator


class NewIdiomCommand(Command):
    def __init__(self, root_word):
        self.root_word = root_word
        self.creator = WordIdiomCreator(root_word)

    def execute(self):
        self.creator.execute()
