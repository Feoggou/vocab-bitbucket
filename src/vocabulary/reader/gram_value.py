from vocabulary.reader.validatable_item_reader import ValidatableItemReader


class GramValueReader(ValidatableItemReader):
    def __init__(self, msg):
        ValidatableItemReader.__init__(self, msg, [
            "noun", "art", "adj", "pron", "num", "vt", "vi", "vb", "adv", "prep", "conj", "interj"
        ])

    def output_valid(self):
        print("Either of - ", ", ".join(self._valid_values))
