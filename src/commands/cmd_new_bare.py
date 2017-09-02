from src.commands.command import Command
from src.word_creator import BareWordCreator


class NewBareCommand(Command):
    def __init__(self, obj: str, opts: dict=None):
        Command.__init__(self, obj, opts)
        self.root_word = obj
        self.creator = BareWordCreator(obj)

    def execute(self):
        self.creator.execute()
