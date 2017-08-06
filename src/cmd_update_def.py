from src.command import Command

from src.def_group import DefGroup


class UpdateDefCommand(Command):

    def __init__(self, root_word):
        self.root_word = root_word

    def create_group(self) -> DefGroup:
        raise NotImplementedError()

    def load_json(self):
        raise NotImplementedError()

    def save_json(self, json_object: dict):
        raise NotImplementedError()

    def execute(self):
        group = self.create_group()
        json_object = self.load_json()

        if "def_groups" not in json_object.keys():
            json_object["def_groups"] = [group]
        else:
            json_object["def_groups"].append(group)

        self.save_json(json_object)
