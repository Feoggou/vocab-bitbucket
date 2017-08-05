import os
import json

from src import config
from src.command import Command
from src.structure_reader import StructureReader
from src.word_info import WordInfo


class AddCommand(Command):
    def read_details(self):
        reader = StructureReader(WordInfo)
        return reader.read()

    def save_json(self, details):
        root_word = details.root_word

        file_name = root_word + ".word"
        full_name = os.path.join(config.OUTPUT_JSON_DIR, file_name)

        with open(full_name, "w", encoding="utf-8") as f:
            json.dump(details.__dict__, f, indent=4, sort_keys=True, ensure_ascii=False)

    def execute(self):
        details = self.read_details()
        self.save_json(details)

        return details
