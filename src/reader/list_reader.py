from src.reader.reader import Reader


class ListReader(Reader):
    def __init__(self, msg, reader):
        self.msg = msg + "... "
        self.reader = reader

    def read(self):
        items = []

        value = self.reader.read()

        while value is not None:
            items.append(value)

            value = self.reader.read()

        return items
