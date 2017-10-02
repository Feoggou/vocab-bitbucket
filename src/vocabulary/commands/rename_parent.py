from vocabulary.command import Command


class RenameParentCommand(Command):
    def __init__(self, target: str, opts: dict=None):
        Command.__init__(self, target, opts)

    def execute(self):
        raise NotImplementedError()

