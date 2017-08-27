import os

from src import config

from src.commands.command import Command


class AddAppliesCommand(Command):
    def __init__(self, word_name: str):
        self.applies_name = word_name

    def execute(self):
        applies_file_name = os.path.join(config.OUTPUT_JSON_DIR, ".applies")

        with open(applies_file_name, "a") as f:
            f.write(self.applies_name + "\n")

        return None
