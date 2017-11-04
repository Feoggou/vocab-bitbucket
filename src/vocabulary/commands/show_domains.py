import os

from .. import config

from ..command import Command


class ShowDomainsCommand(Command):
    def execute(self):
        domain_file_name = os.path.join(config.OUTPUT_JSON_DIR, ".domain")

        if not os.path.exists(domain_file_name):
            return None

        with open(domain_file_name, "r") as f:
            text = f.read()

        print("; ".join(text.split("\n")))

        return None
