from src.commands.command import Command
from src.word_updater import WordIdiomsUpdater
from src.word_creator import WordIdiomCreator

from src import utilities


class AddIdiomsCommand(Command):
    def __init__(self, obj: str, opts: dict=None):
        Command.__init__(self, obj, opts)

        all_words = utilities.get_vocab_words()
        if self.object in all_words:
            self.impl = WordIdiomsUpdater(obj)
        else:
            self.impl = WordIdiomCreator(obj)

    def execute(self):
        self.impl.execute()
