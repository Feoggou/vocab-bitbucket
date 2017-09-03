from ..reader.item_reader import ItemReader


class GramValueReader(ItemReader):
    def __init__(self, msg):
        ItemReader.__init__(self, msg)

    def read(self):
        valid_values = ["noun", "art", "adj", "pron", "num", "vt", "vi", "vb", "adv", "prep", "conj", "interj"]

        print("Either of - ", ", ".join(valid_values))
        value = None

        while value not in valid_values:
            value = super().read()

        return value
