from src.cmd_update import UpdateCommand
from src.def_group import DefGroup
from src.word import Word
from src.structure_reader import StructureReader


class UpdateDefCommand(UpdateCommand):

    def __init__(self, root_word):
        UpdateCommand.__init__(self, root_word)

    def create_group(self) -> DefGroup:
        print("Adding Definition group...")

        return StructureReader(DefGroup).read()

    def update_word(self, word: Word, group):
        if word.def_groups is None:
            word.def_groups = [group]
        else:
            word.def_groups.append(group)
