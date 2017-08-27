from src.groups.readable import Readable
from src.reader.reader import Reader


class StructureReader(Reader):
    def __init__(self, cls, msg=""):
        self.msg = msg + "... " if len(msg) > 0 else ""
        self.Class = cls

    def print_msg(self):
        if len(self.msg) > 0:
            print(self.msg)

    def read(self):
        structure = self.Class()

        self.print_msg()

        for attr in structure.__dict__.keys():
            self.read_attribute(structure, attr)

        return structure

    @staticmethod
    def read_attribute(structure: Readable, attr: str):
        reader = structure.create_reader(attr)

        value = reader.read()

        setattr(structure, attr, value)
