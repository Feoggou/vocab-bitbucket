import os

from .. import config

from ..command import Command


class ShowSubjectsCommand(Command):
    def execute(self):
        subject_file_name = os.path.join(config.OUTPUT_JSON_DIR, ".subject")

        if not os.path.exists(subject_file_name):
            return None

        with open(subject_file_name, "r") as f:
            text = f.read()

        print("; ".join(text.split("\n")))

        return None
