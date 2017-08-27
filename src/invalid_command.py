

class InvalidCommandError(Exception):
    def __init__(self, cmd_name: str):
        self.cmd_name = cmd_name
