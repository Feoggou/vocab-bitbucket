from vocabulary.errors import *


class RenameCommandParser:
    def parse_expression(self, expression: str):
        if "->" not in expression:
            raise BadlyFormattedCommand("No '->' found!")

        items = expression.split("->")

        if len(items) != 2:
            raise BadlyFormattedCommand("Expected only one '->'")

        old = items[0].strip()
        new = items[1].strip()

        old = old.strip('"')
        new = new.strip('"')

        return old, new
