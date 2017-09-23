from ..reader.item_reader import ItemReader

from .. import utilities


class DerivedFormsReader(ItemReader):
    def __init__(self, msg):
        ItemReader.__init__(self, msg)

    def read(self):
        value = None

        valid_values = ["yes", "y", "no", "n"]

        while value not in valid_values:
            utilities.output("valid values are: ", ", ".join(valid_values))

            value = super().read()

            if value == "yes" or value == "y":
                return "yes"

            if value == "no" or value == "n" or value is None:
                return "no"

        raise RuntimeError("Should not have reached here")
