

class ListReader:
    def __init__(self, msg, reader):
        self.msg = msg + "... "
        self.reader = reader

    def read(self):
        items = []

        value = self.reader.read()

        while len(value):
            items.append(value)

            value = self.reader.read()

        return items
