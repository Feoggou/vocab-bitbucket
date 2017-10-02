

class RenameCommandParser:
    def parse_expression(self, expression: str):
        items = expression.split("->")

        old = items[0].strip()
        new = items[1].strip()

        return old, new
