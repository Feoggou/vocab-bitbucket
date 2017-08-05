from src.item_reader import ItemReader
from src.readable import Readable


class WordInfo(Readable):
    def __init__(self, **kwargs):
        Readable.__init__(self)
        self.root_word = self.init_data_member(kwargs, "root_word", "")
        self.origin = self.init_data_member(kwargs, "origin", "")
        self.frequency = self.init_data_member(kwargs, "frequency", -1)

    def __eq__(self, other):
        return self.root_word == other.root_word and \
               self.origin == other.origin and \
               self.frequency == other.frequency

    def __str__(self):
        return "{\n" + \
              "root_word: " + str(self.root_word) + "\n" + \
              "origin: " + str(self.origin) + "\n" + \
              "frequency: " + str(self.frequency) + "\n" + \
              "}\n"

    def create_reader(self, attr: str):
        return {
            "root_word": ItemReader("Root Word"),
            "origin": ItemReader("Origin"),
            "frequency": ItemReader("Frequency"),
        }[attr]
