import os

from src import config

from src.commands.command import Command


class ShowAppliesCommand(Command):
    def execute(self):
        applies_file_name = os.path.join(config.OUTPUT_JSON_DIR, ".applies")

        with open(applies_file_name, "r") as f:
            text = f.read()

        print("; ".join(text.split("\n")))

        return None
