from .command import Command

from vocabulary.app.word.updater import DefinitionUpdater
from vocabulary.app.word.creator import DefinitionCreator

from vocabulary.utils import utilities

from vocabulary.utils.utilities import Printer


class AddDefinitionCommand(Command):
    # TODO: Add a WordCache so we would not always use 'from disk'?
    # TODO: Add a WordRepository collaboorator.
    def __init__(self, target: str, opts: dict=None):
        Command.__init__(self, target, opts)
        self._impl = None

    def _initialize(self, target):
        # TODO: return DefinitionUpdater(target) if word_repo.have_word(target) else DefinitionCreator(target)
        all_words = utilities.get_vocab_words()
        if self.target in all_words:
            self._impl = DefinitionUpdater(target)
        else:
            self._impl = DefinitionCreator(target)

    def _execute(self):
        self._impl.execute()

    def execute(self):
        if self._impl is None:
            self._initialize(self.target)

        self._execute()

        Printer.output_message("\nAdded word: {}\n\n".format(self.target))
