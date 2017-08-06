import os
import json
import copy

from src import config
from src.command import Command
from src.structure_reader import StructureReader
from src.word_info import WordInfo
from src.def_group import DefGroup
from src.word_forms import WordForms
from src.idiom_group import IdiomGroup


class AddCommand(Command):
    def read_details(self):
        word_info = StructureReader(WordInfo).read()
        # TODO: Will be multiple DefGroup-s
        def_group = StructureReader(DefGroup).read()

        print("Word Forms...")
        word_forms = StructureReader(WordForms).read()

        # TODO: Will be multiple IdiomGroup-s
        print("Idiom...")
        idiom_group = StructureReader(IdiomGroup).read()

        return word_info, def_group, word_forms, idiom_group

    def save_json(self, word_info, def_group, word_forms, idiom_group):
        root_word = word_info.root_word

        json_object = copy.deepcopy(word_info.__dict__)
        json_object["def_groups"] = [copy.deepcopy(def_group.__dict__)]
        json_object["idiom_groups"] = [copy.deepcopy(idiom_group.__dict__)]
        json_object["word_forms"] = [copy.deepcopy(word_forms.__dict__)]

        file_name = root_word + ".word"
        full_name = os.path.join(config.OUTPUT_JSON_DIR, file_name)

        with open(full_name, "w", encoding="utf-8") as f:
            json.dump(json_object, f, indent=4, sort_keys=True, ensure_ascii=False)

    def execute(self):
        word_info, def_group, word_forms, idiom_group = self.read_details()
        self.save_json(word_info, def_group, word_forms, idiom_group)

        return word_info, def_group, word_forms, idiom_group
