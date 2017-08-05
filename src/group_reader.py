from src.def_group import DefGroup
from src.item_reader import ItemReader


class DefGroupReader:
    def __init__(self, msg):
        self.msg = msg + "... "

    def print_msg(self):
        print(self.msg)

    def read(self):
        group = DefGroup()

        self.print_msg()

        for attr in group.__dict__.keys():
            self.read_attribute(group, attr)

        return group

    def read_attribute(self, group: DefGroup, attr: str):
        reader = group.create_reader(attr)

        value = reader.read()

        setattr(group, attr, value)
