from src.commands.command import Command
from src.word_updater import WordIdiomsUpdater
from src.word_creator import WordIdiomCreator

from src import utilities


class AddIdiomsCommand(Command):
    def __init__(self, root_word):
        Command.__init__(self, root_word)

        all_words = utilities.get_vocab_words()
        if self.object in all_words:
            self.impl = WordIdiomsUpdater(root_word)
        else:
            self.impl = WordIdiomCreator(root_word)

    def execute(self):
        self.impl.execute()
