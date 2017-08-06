import os
import json

from src import config
from src.command import Command
from src.word_info import WordInfo
from src.def_group import DefGroup
from src.idiom_group import IdiomGroup
from src.word_forms import WordForms
from src.word_data import WordData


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
        # TODO: I want to load the "root word" from the file also -- and check it against file name?
        word_data = WordData()
        json_obj = self.load_json(self.word)

        word_data.word_info = WordInfo(**json_obj)

        word_forms_json = json_obj["word_forms"]
        if "def_groups" in json_obj.keys():
            def_group_json = json_obj["def_groups"][0]
            word_data.def_group = DefGroup(**def_group_json)

        if "idiom_groups" in json_obj.keys():
            idiom_group_json = json_obj["idiom_groups"][0]
            word_data.idiom_group = IdiomGroup(**idiom_group_json)

        word_data.word_forms = WordForms(**word_forms_json)

        return word_data
