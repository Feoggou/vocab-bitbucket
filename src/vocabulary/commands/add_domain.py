from vocabulary.command import Command

from vocabulary.tag.add_domain_tag import AddCategTag


class AddCategCommand(Command):
    def __init__(self, target: str, opts: dict=None):
        Command.__init__(self, target, opts)

    def execute(self):
        adder = AddCategTag(tag=self.target)

        adder.do()

        return None
