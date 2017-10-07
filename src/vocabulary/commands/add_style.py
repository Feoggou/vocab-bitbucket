from vocabulary.command import Command

# from vocabulary.tag.add_categ_tag import AddCategTag


class AddStyleCommand(Command):
    def __init__(self, target: str, opts: dict=None):
        Command.__init__(self, target, opts)

    def execute(self):
        # adder = AddCategTag(tag=self.target)

        # adder.do()

        return None
