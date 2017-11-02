from vocabulary.command import Command

# from vocabulary.tag.add_object_tag import AddObjectTag


class AddObjectCommand(Command):
    def __init__(self, target: str, opts: dict=None):
        Command.__init__(self, target, opts)

    def execute(self):
        # adder = AddObjectTag(tag=self.target)

        # adder.do()

        # return None
        pass
