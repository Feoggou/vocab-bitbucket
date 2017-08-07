import os
import json
import copy

from src import config
from src.command import Command
from src.structure_reader import StructureReader
from src.word_info import WordInfo
from src.word_forms import WordForms

from src.word_data import Word


class AddCommand(Command):
    def __init__(self, root_word: str):
        self.root_word = root_word

    def _read_details(self, word):
        raise NotImplementedError()

    def read_details(self):
        word = Word(self.root_word)

        word.word_info = StructureReader(WordInfo).read()
        self._read_details(word)

        print("Word Forms...")
        word.word_forms = StructureReader(WordForms).read()

        return word

    def _build_json_for_specific_item(self, json_object: dict, word: Word):
        raise NotImplementedError()

    def save_json(self, word: Word):
        # TODO: I want to save root_word in the json file also
        root_word = word.word_info.root_word

        json_object = copy.deepcopy(word.word_info.__dict__)
        self._build_json_for_specific_item(json_object, word)
        json_object["word_forms"] = copy.deepcopy(word.word_forms.__dict__)

        file_name = root_word + ".word"
        full_name = os.path.join(config.OUTPUT_JSON_DIR, file_name)

        with open(full_name, "w", encoding="utf-8") as f:
            json.dump(json_object, f, indent=4, sort_keys=True, ensure_ascii=False)

    def execute(self):
        word = self.read_details()
        self.save_json(word)

        return word
