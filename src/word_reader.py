from src.word_info import WordInfo
from src.item_reader import ItemReader
from src.def_group import Group


class WordReader:

    def read(self):
        word_info = WordInfo()

        for attr in word_info.__dict__.keys():
            self.read_attribute(word_info, attr)

        return word_info

    def read_attribute(self, word_info: WordInfo, attr: str):
        prompt_msg = word_info.get_prompt_msg(attr)

        if attr != "groups":
            value = ItemReader.read_input(prompt_msg)
        else:
            value = self.read_group(prompt_msg)
        setattr(word_info, attr, value)

    def read_group(self, prompt_msg: str):
        value = GroupReader().read(prompt_msg)
        return value


class GroupReader:

    def read(self, prompt_msg: str):
        group = Group()

        for attr in group.__dict__.keys():
            self.read_attribute(group, attr)

        return group

    def read_attribute(self, group: Group, attr: str):
        prompt_msg = group.get_prompt_msg(attr)

        value = ItemReader.read_input(prompt_msg)

        setattr(group, attr, value)