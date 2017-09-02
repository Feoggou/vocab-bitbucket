from ..commands.command import Command

from ..errors import QuitException


class QuitCommand(Command):
    def execute(self):
        raise QuitException()
