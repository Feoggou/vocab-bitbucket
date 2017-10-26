from vocabulary.groups.readable import Readable
from vocabulary.reader.reader import Reader

from vocabulary.utilities import Printer


class StructureReader(Reader):
    def __init__(self, cls, msg=""):
        self.msg = msg + "... " if len(msg) > 0 else ""
        self.Class = cls

        assert issubclass(cls, Readable)

    def read(self):
        Printer.output_message(self.msg)
        structure = self.Class.read()

        return structure
