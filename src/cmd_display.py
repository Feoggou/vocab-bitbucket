import os
import json

from src import config
from src.command import Command
from src.word_info import WordInfo
from src.def_group import DefGroup


class DisplayCommand(Command):
    def __init__(self, arg):
        self.word = arg

    def load_json(self, word: str):
        file_name = word + ".word"
        file_path = os.path.join(config.OUTPUT_JSON_DIR, file_name)

        with open(file_path, "r", encoding="utf-8") as f:
            json_obj = json.load(f)

        return json_obj

    def execute(self):
        json_obj = self.load_json(self.word)
        word_info = WordInfo(**json_obj)

        def_group_json = json_obj["def_groups"][0]
        idiom_group_json = json_obj["idiom_groups"][0]

        def_group = DefGroup(**def_group_json)
        idiom_group = DefGroup(**idiom_group_json)

        return word_info, def_group, idiom_group
