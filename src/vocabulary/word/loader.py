import os
import json

from .. import config
from ..groups.word_builder import WordBuilder

from .word import Word


# TODO: REVIEW
class WordLoader:

    def _read_file(self, word_name: str):
        file_name = word_name + ".word"
        file_path = os.path.join(config.OUTPUT_JSON_DIR, file_name)

        # TODO: should throw WordNotFound on error
        with open(file_path, "r", encoding="utf-8") as f:
            json_obj = json.load(f)

        return json_obj

    def _build(self, word_name: str, json_object: dict) -> Word:
        word = Word(word_name)
        word_builder = WordBuilder()

        word.word_info = word_builder.build_info(json_object)
        word.derived_forms = word_builder.build_forms(json_object)
        word.definitions = word_builder.build_definitions(json_object)
        word.idiom_groups = word_builder.build_idiom_groups(json_object)

        return word

    def load(self, word_name: str) -> Word:
        json_object = self._read_file(word_name)
        word = self._build(word_name, json_object)

        return word
