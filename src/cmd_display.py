import os
import json

from src import config
from src.command import Command
from src.word_displayer import WordDisplayer
from src.word_info import WordInfo


class DisplayCommand(Command):
    def __init__(self, arg):
        self.word = arg

    def load_json(self, word: str):
        file_name = word + ".word"
        file_path = os.path.join(config.OUTPUT_JSON_DIR, file_name)

        with open(file_path, "r", encoding="utf-8") as f:
            json_obj = json.load(f)

        return json_obj

    # def display(self, word_info: WordInfo):
    #     displayer = WordDisplayer(word_info)
    #     displayer()

    def execute(self):
        json_obj = self.load_json(self.word)
        word_info = WordInfo(**json_obj)
        # self.display(word_info)

        return word_info
