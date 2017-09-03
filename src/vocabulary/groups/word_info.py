from ..reader.item_reader import ItemReader
from ..reader.frequency_reader import FrequencyReader
from ..groups.readable import Readable


class WordInfo(Readable):
    def __init__(self, **kwargs):
        Readable.__init__(self)
        self.origin = self.init_data_member(kwargs, "origin", "")
        self.frequency = self.init_data_member(kwargs, "frequency", -1)

    def __eq__(self, other):
        return self.origin == other.origin and \
               self.frequency == other.frequency

    def __str__(self):
        return "{\n" + \
              "origin: " + self.origin + "\n" + \
              "frequency: " + str(self.frequency) + "\n" + \
              "}\n"

    def next_attribute(self):
        yield "origin"
        yield "frequency"

    def create_reader(self, attr: str):
        return {
            "origin": ItemReader("Origin"),
            "frequency": FrequencyReader("Frequency"),
        }[attr]
