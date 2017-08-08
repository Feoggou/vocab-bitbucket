import os
import json

from src import config
from src.word import Word
from src.json_extractor import JsonExtractor


class WordSaver:
    def extract_json(self, word: Word) -> dict:
        extractor = JsonExtractor()

        extractor.extract_info(word)
        extractor.extract_forms(word)
        extractor.extract_def_groups(word)
        extractor.extract_idiom_groups(word)

        return extractor.fetch_result()

    def save_file(self, word_name, json_object: dict):
        file_name = word_name + ".word"
        full_name = os.path.join(config.OUTPUT_JSON_DIR, file_name)

        with open(full_name, "w", encoding="utf-8") as f:
            json.dump(json_object, f, indent=4, sort_keys=True, ensure_ascii=False)

    def save(self, word: Word):
        json_object = self.extract_json(word)
        self.save_file(word.root_word, json_object)
