import os
import json

from src import config
from src.groups.word_builder import WordBuilder
from src.word import Word


class WordLoader:

    def read_file(self, word_name: str):
        file_name = word_name + ".word"
        file_path = os.path.join(config.OUTPUT_JSON_DIR, file_name)

        with open(file_path, "r", encoding="utf-8") as f:
            json_obj = json.load(f)

        return json_obj

    def build(self, word_name: str, json_object: dict) -> Word:
        word = Word(word_name)
        word_builder = WordBuilder()

        word.word_info = word_builder.build_info(json_object)
        word.word_forms = word_builder.build_forms(json_object)
        word.def_groups = word_builder.build_def_groups(json_object)
        word.idiom_groups = word_builder.build_idiom_groups(json_object)

        return word

    def load(self, word_name: str) -> Word:
        json_object = self.read_file(word_name)
        word = self.build(word_name, json_object)

        return word
