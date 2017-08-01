from src.command import Command
from src.word_reader import WordReader


class AddCommand(Command):
    def read_details(self):
        reader = WordReader()
        return reader.read()

    def save_json(self, details):
        raise NotImplementedError()

    def execute(self):
        details = self.read_details()
        self.save_json(details)

        return details
