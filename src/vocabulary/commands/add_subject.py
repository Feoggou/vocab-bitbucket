import os

from .. import config

from ..command import Command


class AddSubjectCommand(Command):
    def __init__(self, target: str, opts: dict=None):
        Command.__init__(self, target, opts)

    def execute(self):
        subject_file_name = os.path.join(config.OUTPUT_JSON_DIR, ".subject")

        with open(subject_file_name, "a") as f:
            f.write(self.target + "\n")

        return None
