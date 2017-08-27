import os

from src import config

from src.commands.command import Command


class ShowSimilarCommand(Command):
    def execute(self):
        similar_file_name = os.path.join(config.OUTPUT_JSON_DIR, ".similar")

        with open(similar_file_name, "r") as f:
            text = f.read()

        print("; ".join(text.split("\n")))

        return None
