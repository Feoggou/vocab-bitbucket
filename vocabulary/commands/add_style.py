from vocabulary.commands.command import Command

from vocabulary.tag.add_style_tag import AddStyleTag


class AddStyleCommand(Command):
    def __init__(self, target: str, opts: dict=None):
        Command.__init__(self, target, opts)

    def execute(self):
        adder = AddStyleTag(tag=self.target)

        adder.do()

        return None
