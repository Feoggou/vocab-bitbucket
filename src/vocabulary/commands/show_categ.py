import os

from .. import config

from ..commands.command import Command


class ShowCategCommand(Command):
    def execute(self):
        categ_file_name = os.path.join(config.OUTPUT_JSON_DIR, ".categ")

        if not os.path.exists(categ_file_name):
            return None

        with open(categ_file_name, "r") as f:
            text = f.read()

        print("; ".join(text.split("\n")))

        return None
