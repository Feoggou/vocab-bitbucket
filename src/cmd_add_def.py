import copy

from src.cmd_add import AddCommand
from src.structure_reader import StructureReader
from src.def_group import DefGroup
from src.word_data import Word


class AddDefCommand(AddCommand):
    def __init__(self, root_word: str):
        AddCommand.__init__(self, root_word)

    def _read_details(self, word: Word):
        print("\nAdding Definition...")

        word.def_group = StructureReader(DefGroup).read()

    def _build_json_for_specific_item(self, json_object: dict, word: Word):
        json_object["def_groups"] = [copy.deepcopy(word.def_group.__dict__)]