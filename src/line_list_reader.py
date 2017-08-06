from src.item_reader import ItemReader


class LineListReader(ItemReader):
    def __init__(self, msg):
        ItemReader.__init__(self, msg)

    def read(self):
        value = super().read()

        items = value.split(", ")

        return items
