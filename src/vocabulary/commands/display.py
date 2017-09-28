from ..commands.command import Command
from ..word.word_loader import WordLoader


class DisplayCommand(Command):
    def __init__(self, target: str, opts: dict=None):
        Command.__init__(self, target, opts)

    def execute(self):
        # TODO: I want to load the "root word" from the file also -- and check it against file name?
        loader = WordLoader()
        word = loader.load(self.target)

        return word
