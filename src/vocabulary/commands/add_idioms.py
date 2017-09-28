from ..commands.command import Command

from ..word.word_updater import WordIdiomsUpdater
from ..word.word_creator import WordIdiomCreator

from .. import utilities


class AddIdiomsCommand(Command):
    def __init__(self, target: str, opts: dict=None):
        Command.__init__(self, target, opts)
        self._impl = None

    def _initialize(self, target):
        all_words = utilities.get_vocab_words()
        if self.target in all_words:
            self._impl = WordIdiomsUpdater(target)
        else:
            self._impl = WordIdiomCreator(target)

    def _execute(self):
        self._impl.execute()

    def execute(self):
        if self._impl is None:
            self._initialize(self.target)

        self._execute()
