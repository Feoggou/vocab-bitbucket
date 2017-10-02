import os

from .. import config

from ..command import Command


class AddParentCommand(Command):
    def __init__(self, target: str, opts: dict=None):
        Command.__init__(self, target, opts)

    def execute(self):
        parent_file_name = os.path.join(config.OUTPUT_JSON_DIR, ".parent")

        with open(parent_file_name, "a") as f:
            f.write(self.target + "\n")

        return None
