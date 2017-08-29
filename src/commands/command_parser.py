from src.commands.command import Command
from src.commands.cmd_quit import QuitCommand


class CommandParser:
    def parse(self, line: str) -> Command:
        return QuitCommand()
