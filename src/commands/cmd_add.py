from src.commands.command import Command

from src.word import Word
from src.word_loader import WordLoader
from src.word_saver import WordSaver


class AddCommand(Command):

    def __init__(self, root_word):
        self.root_word = root_word

    def create_group(self):
        raise NotImplementedError()

    def load_word(self) -> Word:
        return WordLoader().load(self.root_word)

    def save_word(self, word: Word):
        WordSaver().save(word)

    def update_word(self, word: Word, group):
        raise NotImplementedError()

    def execute(self):
        word = self.load_word()
        group = self.create_group()

        self.update_word(word, group)
        self.save_word(word)

        return word
