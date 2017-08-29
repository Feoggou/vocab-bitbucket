from src.commands.command import Command
from src.word_updater import WordDefUpdater
from src.word_creator import WordDefCreator

from src import utilities


class AddDefCommand(Command):
    def __init__(self, root_word):
        Command.__init__(self, root_word)

        all_words = utilities.get_vocab_words()
        if self.object in all_words:
            self.impl = WordDefUpdater(root_word)
        else:
            self.impl = WordDefCreator(root_word)

    def execute(self):
        self.impl.execute()
