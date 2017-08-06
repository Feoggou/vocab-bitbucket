import copy

from src.cmd_add import AddCommand
from src.structure_reader import StructureReader
from src.idiom_group import IdiomGroup
from src.word_data import WordData


class AddIdiomCommand(AddCommand):
    def __init__(self, root_word: str):
        AddCommand.__init__(self, root_word)

    def _read_details(self, word_data: WordData):
        print("\nAdding Idiom...")

        word_data.idiom_group = StructureReader(IdiomGroup).read()

    def _build_json_for_specific_item(self, json_object: dict, word_data: WordData):
        json_object["idiom_groups"] = [copy.deepcopy(word_data.idiom_group.__dict__)]
