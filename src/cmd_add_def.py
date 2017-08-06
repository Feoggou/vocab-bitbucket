import copy

from src.cmd_add import AddCommand
from src.structure_reader import StructureReader
from src.def_group import DefGroup
from src.word_data import WordData


class AddDefCommand(AddCommand):
    def __init__(self, root_word: str):
        AddCommand.__init__(self, root_word)

    def _read_details(self, word_data: WordData):
        print("\nAdding Definition...")

        word_data.def_group = StructureReader(DefGroup).read()

    def _build_json_for_specific_item(self, json_object: dict, word_data: WordData):
        json_object["def_groups"] = [copy.deepcopy(word_data.def_group.__dict__)]