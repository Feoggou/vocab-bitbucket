from vocabulary.reader.item import ItemReader


class GramValueReader(ItemReader):
    def __init__(self, msg):
        ItemReader.__init__(self, msg)
        self._valid_values = ["noun", "art", "adj", "pron", "num", "vt", "vi", "vb", "adv", "prep", "conj", "interj"]

    def output_valid(self):
        print("Either of - ", ", ".join(self._valid_values))

    def is_valid(self, value: str):
        return value in self._valid_values

    def read(self):
        value = None

        self.output_valid()

        while not self.is_valid(value):
            value = super().read()

        return value
