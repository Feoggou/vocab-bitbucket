from ..commands.command import Command
from ..word_updater import WordIdiomsUpdater
from ..word_creator import WordIdiomCreator

from .. import utilities


class AddIdiomsCommand(Command):
    def __init__(self, obj: str, opts: dict=None):
        Command.__init__(self, obj, opts)
        self._impl = None

    def _initialize(self, obj):
        all_words = utilities.get_vocab_words()
        if self.object in all_words:
            self._impl = WordIdiomsUpdater(obj)
        else:
            self._impl = WordIdiomCreator(obj)

    def _execute(self):
        self._impl.execute()

    def execute(self):
        if self._impl is None:
            self._initialize(self.object)

        self._execute()
