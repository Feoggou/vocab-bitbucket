from src.commands.command import Command
from src.word_creator import BareWordCreator


class NewBareCommand(Command):
    def __init__(self, root_word):
        Command.__init__(self, root_word)
        self.root_word = root_word
        self.creator = BareWordCreator(root_word)

    def execute(self):
        self.creator.execute()
