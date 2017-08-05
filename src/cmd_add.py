import os
import json
import copy

from src import config
from src.command import Command
from src.structure_reader import StructureReader
from src.word_info import WordInfo
from src.def_group import DefGroup


class AddCommand(Command):
    def read_details(self):
        word_info = StructureReader(WordInfo).read()
        # TODO: Will be multiple DefGroup-s
        def_group = StructureReader(DefGroup).read()

        return word_info, def_group

    def save_json(self, word_info, def_group):
        root_word = word_info.root_word

        json_object = copy.deepcopy(word_info.__dict__)
        json_object["def_groups"] = [copy.deepcopy(def_group.__dict__)]

        file_name = root_word + ".word"
        full_name = os.path.join(config.OUTPUT_JSON_DIR, file_name)

        with open(full_name, "w", encoding="utf-8") as f:
            json.dump(json_object, f, indent=4, sort_keys=True, ensure_ascii=False)

    def execute(self):
        word_info, def_group = self.read_details()
        self.save_json(word_info, def_group)

        return word_info, def_group
