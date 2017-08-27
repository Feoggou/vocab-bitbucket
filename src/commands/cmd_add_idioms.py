from src.commands.cmd_add import AddCommand
from src.groups.idiom_group import IdiomGroup
from src.word import Word
from src.reader.structure_reader import StructureReader


class AddIdiomsCommand(AddCommand):

    def __init__(self, root_word):
        AddCommand.__init__(self, root_word)

    def create_group(self) -> IdiomGroup:
        print("Adding Idiom group...")

        return StructureReader(IdiomGroup).read()

    def update_word(self, word: Word, group):
        if word.idiom_groups is None:
            word.idiom_groups = [group]
        else:
            word.idiom_groups.append(group)
