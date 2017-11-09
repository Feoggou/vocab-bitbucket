from vocabulary.reader.item import ItemReader
from vocabulary.reader.frequency import FrequencyReader
from vocabulary.entries.readable import Readable


class WordInfo(Readable):
    def __init__(self, origin: str="", frequency: int=-1, **kwargs):
        Readable.__init__(self)
        # NOTE: need kwargs because of how the WordInfo is created when reading from word json
        self.origin = origin
        self.frequency = frequency

    def __eq__(self, other):
        return self.origin == other.origin and \
               self.frequency == other.frequency

    def __str__(self):
        return "{\n" + \
              "origin: " + self.origin + "\n" + \
              "frequency: " + str(self.frequency) + "\n" + \
              "}\n"

    @staticmethod
    def read():
        return WordInfo(
            origin=ItemReader("Origin").read(),
            frequency=FrequencyReader("Frequency").read()
        )
