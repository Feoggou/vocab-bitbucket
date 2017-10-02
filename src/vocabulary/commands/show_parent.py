import os

from .. import config

from ..command import Command


class ShowParentCommand(Command):
    def execute(self):
        parent_file_name = os.path.join(config.OUTPUT_JSON_DIR, ".parent")

        if not os.path.exists(parent_file_name):
            return None

        with open(parent_file_name, "r") as f:
            text = f.read()

        print("; ".join(text.split("\n")))

        return None
