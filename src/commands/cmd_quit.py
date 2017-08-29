from src.commands.command import Command


class QuitCommand(Command):
    def execute(self):
        raise NotImplementedError()
