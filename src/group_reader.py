from src.def_group import Group
from src.item_reader import ItemReader


class GroupReader:
    def __init__(self, msg):
        self.msg = msg + "... "

    def print_msg(self):
        print(self.msg)

    def read(self):
        group = Group()

        self.print_msg()

        for attr in group.__dict__.keys():
            self.read_attribute(group, attr)

        return group

    def read_attribute(self, group: Group, attr: str):
        prompt_msg = group.get_prompt_msg(attr)

        value = ItemReader.read(prompt_msg)

        setattr(group, attr, value)