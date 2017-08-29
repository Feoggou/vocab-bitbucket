import os

from src import config

from src.commands.command import Command


class AddCategCommand(Command):
    def __init__(self, word_name: str):
        Command.__init__(self, word_name)

    def execute(self):
        categ_file_name = os.path.join(config.OUTPUT_JSON_DIR, ".categ")

        with open(categ_file_name, "a") as f:
            f.write(self.object + "\n")

        return None
