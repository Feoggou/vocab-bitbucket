from vocabulary.domain.entries.reader.item import ItemReader
from vocabulary.domain.entries.reader.frequency import FrequencyReader
from vocabulary.domain.entries.readable import Readable


# TODO: refactor & test
class Metadata(Readable):
    def __init__(self, origin: str="", frequency: int=-1, **kwargs):
        Readable.__init__(self)
        # NOTE: need kwargs because of how the Metadata is created when reading from word json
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
        return Metadata(
            origin=ItemReader("Origin").read(),
            frequency=FrequencyReader("Frequency").read()
        )
