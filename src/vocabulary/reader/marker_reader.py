from vocabulary.reader.item import ItemReader


class MarkerReader(ItemReader):
    def __init__(self, msg, valid_values: dict):
        ItemReader.__init__(self, msg)
        self._valid_values = valid_values

    def output_valid(self):
        valid_values = ["{} - {}".format(x, self._valid_values[x]) for x in self._valid_values]

        print("\nValid values: ")
        print("\n".join(valid_values))

    def is_valid(self, value: str):
        return value in self._valid_values

    def read(self):
        value = None

        while not self.is_valid(value):
            self.output_valid()

            value = super().read()

        return value
