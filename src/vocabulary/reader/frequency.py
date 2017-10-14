from vocabulary.reader.item import ItemReader


class FrequencyReader(ItemReader):
    def __init__(self, msg):
        ItemReader.__init__(self, msg)

        self._valid_values = {
            "-1": "Have no idea (not mentioned?)",
            "0": "Unused (i.e. arhaic)",
            "1": "1/5 (Used rarely - in bottom 50% of used)",
            "2": "2/5 (Used occasionally - in top 30K)",
            "3": "3/5 (Common - in top 10K)",
            "4": "4/5 (Very common - in top 4K)",
            "5": "5/5 (Extremely common - in top 1K)"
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
