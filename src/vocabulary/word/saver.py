import os
import json

from .. import config
from ..json_extractor import JsonExtractor

from .word import Word


# TODO: REVIEW
class WordSaver:
    def _extract_json(self, word: Word) -> dict:
        extractor = JsonExtractor(word)

        extractor.extract_info()
        extractor.extract_forms()
        extractor.extract_definitions()
        extractor.extract_idiom_groups()

        return extractor.fetch_result()

    def _save_file(self, word_name, json_object: dict):
        # TODO: what about word_name-s that are multi-word, e.g. "slough of despond"?
        file_name = word_name + ".word"
        full_name = os.path.join(config.OUTPUT_JSON_DIR, file_name)

        with open(full_name, "w", encoding="utf-8") as f:
            json.dump(json_object, f, indent=4, sort_keys=True, ensure_ascii=False)

    def save(self, word: Word):
        json_object = self._extract_json(word)
        self._save_file(word.word_name, json_object)
