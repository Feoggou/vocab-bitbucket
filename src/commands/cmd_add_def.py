from src.commands.command import Command
from src.word_updater import WordDefUpdater
from src.word_creator import WordDefCreator

from src import utilities


class AddDefCommand(Command):
    def __init__(self, obj: str, opts: dict=None):
        Command.__init__(self, obj, opts)

        all_words = utilities.get_vocab_words()
        if self.object in all_words:
            self.impl = WordDefUpdater(obj)
        else:
            self.impl = WordDefCreator(obj)

    def execute(self):
        self.impl.execute()
