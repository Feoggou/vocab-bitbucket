from src.item_reader import ItemReader
from src.structure_reader import StructureReader
from src.list_reader import ListReader
from src.readable import Readable

from src.def_group import DefGroup


class WordInfo(Readable):
    def __init__(self):
        Readable.__init__(self)
        self.word = ""
        self.origin = ""
        self.frequency = 4
        self.groups = []
        self.idioms = []

    def __eq__(self, other):
        return self.word == other.word and \
               self.origin == other.origin and \
               self.frequency == other.frequency and \
               sorted(self.groups) == sorted(other.groups) and \
               sorted(self.idioms) == sorted(other.idioms)

    def __str__(self):
        # TODO: rename "word" -> "root_word"
        return "{\n" + \
              "word: " + str(self.word) + "\n" + \
              "origin: " + str(self.origin) + "\n" + \
              "frequency: " + str(self.frequency) + "\n" + \
              "groups: " + str(self.groups) + "\n" + \
              "idioms: " + str(self.idioms) + "\n" + \
              "}\n"

    def create_reader(self, attr: str):
        return {
            "word": ItemReader("Word name"),
            "origin": ItemReader("Origin"),
            "frequency": ItemReader("Frequency"),
            "groups": ListReader("Adding groups of definitions", StructureReader(DefGroup, "Def Group")),
            "idioms": ListReader("Adding idioms", ItemReader("Idiom"))
        }[attr]
