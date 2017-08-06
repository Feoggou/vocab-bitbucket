from src.cmd_add import AddCommand
from src.structure_reader import StructureReader
from src.def_group import DefGroup
from src.word_data import WordData


class AddDefCommand(AddCommand):
    def __init__(self):
        AddCommand.__init__(self)

    def _read_details(self, word_data: WordData):
        print("\nAdding Definition...")

        word_data.def_group = StructureReader(DefGroup).read()

