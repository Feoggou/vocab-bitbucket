from src.commands.cmd_new import NewCommand
from src.reader.structure_reader import StructureReader
from src.groups.def_group import DefGroup
from src.word import Word


class NewDefCommand(NewCommand):
    def __init__(self, root_word: str):
        NewCommand.__init__(self, root_word)

    def _read_details(self, word: Word):
        print("\nAdding Definition...\n")

        word.def_groups = [StructureReader(DefGroup).read()]
