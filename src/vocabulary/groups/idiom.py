from vocabulary.reader.not_empty_item import NotEmptyItemReader

from ..groups.definition import Definition


class IdiomGroup(Definition):
    def __init__(self, expression, **kwargs):
        self.expression = expression

        Definition.__init__(self, **kwargs)

    def __str__(self):
        text = super().__str__()
        result = text[0:2] + \
            "expression = " + self.expression + "\n" + \
            text[2:-1]

        return result

    def __eq__(self, other):
        return super().__eq__(other) and \
               self.expression == other.expression

    @staticmethod
    def read():
        # TODO: IdiomGroup should take a Definition as argument
        return IdiomGroup(
            expression=NotEmptyItemReader("Expression").read(),
            **Definition.read().__dict__
        )
