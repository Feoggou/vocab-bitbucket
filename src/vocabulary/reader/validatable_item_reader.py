from vocabulary.reader.item import ItemReader


class ItemReaderWithConditionalValidity(ItemReader):
    def __init__(self, msg):
        ItemReader.__init__(self, msg)

    def output_valid(self):
        raise NotImplementedError()

    def is_valid(self, value: str):
        raise NotImplementedError()

    def read(self):
        value = None

        while not self.is_valid(value):
            self.output_valid()

            value = super().read()

        return value


class ItemReaderWithSetOfPossibleValues(ItemReaderWithConditionalValidity):
    def __init__(self, msg, valid_values):
        ItemReaderWithConditionalValidity.__init__(self, msg)
        self._valid_values = valid_values

    def output_valid(self):
        raise NotImplementedError()

    def is_valid(self, value: str):
        return value in self._valid_values
