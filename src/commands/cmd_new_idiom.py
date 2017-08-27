from src.commands.cmd_new import NewCommand
from src.reader.structure_reader import StructureReader
from src.groups.idiom_group import IdiomGroup
from src.word import Word


class NewIdiomCommand(NewCommand):
    def __init__(self, root_word: str):
        NewCommand.__init__(self, root_word)

    def _read_details(self, word: Word):
        print("\nAdding Idiom...")

        word.idiom_groups = [StructureReader(IdiomGroup).read()]

