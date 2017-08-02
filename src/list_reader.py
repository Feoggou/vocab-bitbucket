from src.def_group import DefGroup
from src.item_reader import ItemReader


class ListReader:
    def __init__(self, msg):
        self.msg = msg + "... "

    def read(self):
        items = []

        # works only with strings and ints, not with Groups
        value = ItemReader(self.msg).read()

        while len(value):
            items.append(value)

            value = ItemReader(self.msg).read()

        return items
