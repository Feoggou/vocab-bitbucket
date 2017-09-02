from src.commands.command import Command

from src.errors import QuitException


class QuitCommand(Command):
    def execute(self):
        raise QuitException()
