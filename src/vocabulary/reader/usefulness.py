from vocabulary.reader.item import ItemReader


class UsefulnessReader(ItemReader):
    def __init__(self, msg):
        ItemReader.__init__(self, msg)
        self._valid_values = {
            "-1": "I'm clueless",
            "0": "Useless",
            "1": "It might fit somewhere",
            "2": "I could use it",
            "3": "I'd like to use it",
            "4": "I SHOULD use this",
            "5": "I MUST use this"
        }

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
