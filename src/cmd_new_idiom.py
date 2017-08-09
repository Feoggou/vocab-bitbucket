import copy

from src.cmd_new import NewCommand
from src.structure_reader import StructureReader
from src.idiom_group import IdiomGroup
from src.word import Word


class NewIdiomCommand(NewCommand):
    def __init__(self, root_word: str):
        NewCommand.__init__(self, root_word)

    def _read_details(self, word: Word):
        print("\nAdding Idiom...")

        word.idiom_groups = [StructureReader(IdiomGroup).read()]

    def _build_json_for_specific_item(self, json_object: dict, word: Word):
        json_object["idiom_groups"] = [copy.deepcopy(word.idiom_groups.__dict__)]
