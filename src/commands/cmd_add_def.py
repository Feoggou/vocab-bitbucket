from ..commands.command import Command
from ..word_updater import WordDefUpdater
from ..word_creator import WordDefCreator

from .. import utilities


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
