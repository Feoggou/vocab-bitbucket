import copy

from src.cmd_new import NewCommand
from src.structure_reader import StructureReader
from src.def_group import DefGroup
from src.word import Word


class NewDefCommand(NewCommand):
    def __init__(self, root_word: str):
        NewCommand.__init__(self, root_word)

    def _read_details(self, word: Word):
        print("\nAdding Definition...\n")

        word.def_groups = [StructureReader(DefGroup).read()]

    def _build_json_for_specific_item(self, json_object: dict, word: Word):
        json_object["def_groups"] = [copy.deepcopy(word.def_groups.__dict__)]