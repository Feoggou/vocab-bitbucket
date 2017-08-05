from src.reader import Reader


class ItemReader(Reader):
    def __init__(self, msg):
        self.msg = msg + ": "

    def read(self):
        return input(self.msg)
