from src.command import Command


class AddCategCommand(Command):
    def __init__(self, word_name: str):
        self.categ_name = word_name

    def execute(self):
        return None
