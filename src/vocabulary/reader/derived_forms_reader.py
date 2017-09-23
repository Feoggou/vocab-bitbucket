from ..reader.item_reader import ItemReader

from .. import utilities


class DerivedFormsReader(ItemReader):
    def __init__(self, msg):
        ItemReader.__init__(self, msg)
        self.valid_values = ["yes", "y", "no", "n"]

    def _read_new_value(self):
        utilities.output("valid values are: ", ", ".join(self.valid_values))

        value = super().read()

        if value == "yes" or value == "y":
            return "yes"

        if value == "no" or value == "n" or value is None:
            return "no"

        return value

    def read(self):
        value = None

        while value not in self.valid_values:
            value = self._read_new_value()

        return value
