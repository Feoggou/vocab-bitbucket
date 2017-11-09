from vocabulary.reader.not_empty_item import NotEmptyItemReader

from ..groups.def_group import DefGroup


class IdiomGroup(DefGroup):
    def __init__(self, expression, **kwargs):
        self.expression = expression

        DefGroup.__init__(self, **kwargs)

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
        # TODO: IdiomGroup should take a DefGroup as argument
        return IdiomGroup(
            expression=NotEmptyItemReader("Idiom").read(),
            **DefGroup.read().__dict__
        )
