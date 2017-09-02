from src.commands.command import Command
from src.word_loader import WordLoader


class DisplayCommand(Command):
    def __init__(self, obj: str, opts: dict=None):
        Command.__init__(self, obj, opts)

    def execute(self):
        # TODO: I want to load the "root word" from the file also -- and check it against file name?
        loader = WordLoader()
        word = loader.load(self.object)

        return word
