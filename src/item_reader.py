

class ItemReader:
    def __init__(self, msg):
        self.msg = msg + ": "

    def read(self):
        return input(self.msg)
