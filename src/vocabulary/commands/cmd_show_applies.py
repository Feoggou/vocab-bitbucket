import os

from .. import config

from ..commands.command import Command


class ShowAppliesCommand(Command):
    def execute(self):
        applies_file_name = os.path.join(config.OUTPUT_JSON_DIR, ".applies")

        if not os.path.exists(applies_file_name):
            return None

        with open(applies_file_name, "r") as f:
            text = f.read()

        print("; ".join(text.split("\n")))

        return None
