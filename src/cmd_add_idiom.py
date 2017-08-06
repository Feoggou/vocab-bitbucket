from src.cmd_add import AddCommand
from src.structure_reader import StructureReader
from src.idiom_group import IdiomGroup
from src.word_data import WordData


class AddIdiomCommand(AddCommand):
    def __init__(self):
        AddCommand.__init__(self)

    def _read_details(self, word_data: WordData):
        print("\nAdding Idiom...")

        word_data.idiom_group = StructureReader(IdiomGroup).read()
