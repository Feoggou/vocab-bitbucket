from src.commands.command import Command
from src.word_updater import WordIdiomsUpdater


class AddIdiomsCommand(Command):
    def __init__(self, root_word):
        self.root_word = root_word
        self.updater = WordIdiomsUpdater(root_word)

    def execute(self):
        self.updater.execute()
