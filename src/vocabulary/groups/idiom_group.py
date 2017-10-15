from vocabulary.reader.not_empty_item import NotEmptyItemReader

from ..groups.def_group import DefGroup


class IdiomGroup(DefGroup):
    def __init__(self, **kwargs):
        self.idiom = self.init_data_member(kwargs, "idiom", "")

        if "idiom" in kwargs:
            del kwargs["idiom"]

        DefGroup.__init__(self, **kwargs)

    def __str__(self):
        text = super().__str__()
        result = text[0:2] + \
            "idiom = " + self.idiom + "\n" + \
            text[2:-1]

        return result

    def next_attribute(self):
        yield "idiom"

        for x in super().next_attribute():
            yield x

    def __eq__(self, other):
        return super().__eq__(other) and \
            self.idiom == other.idiom

    def create_reader(self, attr: str):
        try:
            return super().create_reader(attr)
        except KeyError:
            return {
                "idiom": NotEmptyItemReader("Idiom")
            }[attr]
