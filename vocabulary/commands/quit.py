from vocabulary.commands.command import Command

from vocabulary.utils.errors import QuitException


class QuitCommand(Command):
    def execute(self):
        raise QuitException()
