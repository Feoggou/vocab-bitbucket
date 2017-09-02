import os

from .. import config
from ..reader.line_list_reader import LineListReader


class AppliesReader(LineListReader):
    def __init__(self, msg):
        LineListReader.__init__(self, msg)

    def read(self):
        applies_file_name = os.path.join(config.OUTPUT_JSON_DIR, ".applies")

        if not os.path.exists(applies_file_name):
            print("There is no 'applies to' file. You should probably cancel this operation and add it.")
            return []

        with open(applies_file_name, "r") as f:
            text = f.read()

        valid_values = text.split("\n")
        print("; ".join(valid_values))

        print("\nValid values: ", ", ".join(valid_values))

        while True:
            items = super().read()

            if len(items) == 0:
                return items

            # accept items only if ALL of them are valid.
            if len([x for x in items if x in valid_values]) == len(items):
                return items
