from src.commands.cmd_add import AddCommand
from src.groups.def_group import DefGroup
from src.word import Word
from src.reader.structure_reader import StructureReader


class AddDefCommand(AddCommand):

    def __init__(self, root_word):
        AddCommand.__init__(self, root_word)

    def create_group(self) -> DefGroup:
        print("Adding Definition group...")

        return StructureReader(DefGroup).read()

    def update_word(self, word: Word, group):
        if word.def_groups is None:
            word.def_groups = [group]
        else:
            word.def_groups.append(group)
