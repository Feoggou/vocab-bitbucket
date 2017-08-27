from src.reader.item_reader import ItemReader


class NonEmptyReader(ItemReader):
    def __init__(self, msg):
        ItemReader.__init__(self, msg)

    def read(self):
        value = None
        while value is None:
            print("\nNOTE: value must not be none")
            value = super().read()

        return value
