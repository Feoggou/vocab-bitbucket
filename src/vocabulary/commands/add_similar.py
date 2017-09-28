import os

from .. import config

from ..commands.command import Command


class AddSimilarCommand(Command):
    def __init__(self, target: str, opts: dict=None):
        Command.__init__(self, target, opts)

    def execute(self):
        similar_file_name = os.path.join(config.OUTPUT_JSON_DIR, ".similar")

        with open(similar_file_name, "a") as f:
            f.write(self.target + "\n")

        return None
