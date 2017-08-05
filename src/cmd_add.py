from src.command import Command
from src.structure_reader import StructureReader
from src.word_info import WordInfo


class AddCommand(Command):
    def read_details(self):
        reader = StructureReader(WordInfo)
        return reader.read()

    def save_json(self, details):
        raise NotImplementedError()

    def execute(self):
        details = self.read_details()
        self.save_json(details)

        return details
