import os

from src import config

from src.commands.command import Command


class AddAppliesCommand(Command):
    def __init__(self, obj: str, opts: dict=None):
        Command.__init__(self, obj, opts)

    def execute(self):
        applies_file_name = os.path.join(config.OUTPUT_JSON_DIR, ".applies")

        with open(applies_file_name, "a") as f:
            f.write(self.object + "\n")

        return None
