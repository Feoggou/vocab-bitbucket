import os

from src import config

from src.commands.command import Command


class ShowCategCommand(Command):
    def execute(self):
        categ_file_name = os.path.join(config.OUTPUT_JSON_DIR, ".categ")

        with open(categ_file_name, "r") as f:
            text = f.read()

        print("; ".join(text.split("\n")))

        return None
