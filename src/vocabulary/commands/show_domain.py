import os

from .. import config

from ..command import Command


class ShowDomainCommand(Command):
    def execute(self):
        categ_file_name = os.path.join(config.OUTPUT_JSON_DIR, ".domain")

        if not os.path.exists(categ_file_name):
            return None

        with open(categ_file_name, "r") as f:
            text = f.read()

        print("; ".join(text.split("\n")))

        return None
