import os

from src import config

from src.commands.command import Command


class AddSimilarCommand(Command):
    def __init__(self, word_name: str):
        self.similar_name = word_name

    def execute(self):
        similar_file_name = os.path.join(config.OUTPUT_JSON_DIR, ".similar")

        with open(similar_file_name, "a") as f:
            f.write(self.similar_name + "\n")

        return None
