from src.commands.command import Command
from src.word_loader import WordLoader


class DisplayCommand(Command):
    def __init__(self, arg):
        self.word_name = arg

    def execute(self):
        # TODO: I want to load the "root word" from the file also -- and check it against file name?
        loader = WordLoader()
        word = loader.load(self.word_name)

        return word
