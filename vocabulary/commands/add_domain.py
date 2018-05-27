from vocabulary.commands.command import Command

from vocabulary.tag.add_domain_tag import AddDomainTag


class AddDomainCommand(Command):
    def __init__(self, target: str, opts: dict=None):
        Command.__init__(self, target, opts)

    def execute(self):
        adder = AddDomainTag(tag=self.target)

        adder.do()

        return None
