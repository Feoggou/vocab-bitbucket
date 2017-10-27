from vocabulary.reader.item_reader_with_set_of_possible_values import ItemReaderWithSetOfPossibleValues

from vocabulary import utilities


class DerivedFormsItemReader(ItemReaderWithSetOfPossibleValues):
    def __init__(self, msg):
        ItemReaderWithSetOfPossibleValues.__init__(self, msg, ["yes", "y", "no", "n"])

    def output_valid(self):
        utilities.output("valid values are: ", ", ".join(self._valid_values))

    def read(self):
        value = super().read()

        if value == "y":
            return "yes"

        if value == "n" or value is None:
            return "no"

        return value
