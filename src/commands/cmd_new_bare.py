from src.commands.cmd_new import NewCommand


class NewBareCommand(NewCommand):
    def __init__(self, root_word: str):
        NewCommand.__init__(self, root_word)

    def _read_details(self, word):
        pass
