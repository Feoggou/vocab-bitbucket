from ..commands.command import Command
from ..word_creator import BareWordCreator


class NewBareCommand(Command):
    def __init__(self, obj: str, opts: dict=None):
        Command.__init__(self, obj, opts)
        self._creator = BareWordCreator(obj)

    def execute(self):
        self._creator.execute()
