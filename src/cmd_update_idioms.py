from src.cmd_update import UpdateCommand
from src.idiom_group import IdiomGroup
from src.word import Word
from src.structure_reader import StructureReader


class UpdateIdiomsCommand(UpdateCommand):

    def __init__(self, root_word):
        UpdateCommand.__init__(self, root_word)

    def create_group(self) -> IdiomGroup:
        print("Adding Idiom group...")

        return StructureReader(IdiomGroup).read()

    def update_word(self, word: Word, group):
        if word.idiom_groups is None:
            word.idiom_groups = [group]
        else:
            word.idiom_groups.append(group)
