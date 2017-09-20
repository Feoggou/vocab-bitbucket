import os

from .. import config

from ..commands.command import Command


class AddCategCommand(Command):
    def __init__(self, target: str, opts: dict=None):
        Command.__init__(self, target, opts)

    def execute(self):
        categ_file_name = os.path.join(config.OUTPUT_JSON_DIR, ".categ")

        with open(categ_file_name, "a") as f:
            f.write(self.target + "\n")

        return None
