import copy

from src.cmd_add import AddCommand
from src.structure_reader import StructureReader
from src.idiom_group import IdiomGroup
from src.word_data import Word


class AddIdiomCommand(AddCommand):
    def __init__(self, root_word: str):
        AddCommand.__init__(self, root_word)

    def _read_details(self, word: Word):
        print("\nAdding Idiom...")

        word.idiom_group = StructureReader(IdiomGroup).read()

    def _build_json_for_specific_item(self, json_object: dict, word: Word):
        json_object["idiom_groups"] = [copy.deepcopy(word.idiom_group.__dict__)]
