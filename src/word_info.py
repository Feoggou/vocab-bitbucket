from src.item_reader import ItemReader
from src.structure_reader import StructureReader
from src.list_reader import ListReader
from src.readable import Readable

from src.def_group import DefGroup


class WordInfo(Readable):
    def __init__(self, **kwargs):
        Readable.__init__(self)
        self.root_word = self.init_data_member(kwargs, "root_word", "")
        self.origin = self.init_data_member(kwargs, "origin", "")
        self.frequency = self.init_data_member(kwargs, "frequency", 4)
        self.groups = self.init_data_member(kwargs, "groups", [])
        self.idioms = self.init_data_member(kwargs, "idioms", [])

    def __eq__(self, other):
        return self.root_word == other.root_word and \
               self.origin == other.origin and \
               self.frequency == other.frequency and \
               sorted(self.groups) == sorted(other.groups) and \
               sorted(self.idioms) == sorted(other.idioms)

    def __str__(self):
        return "{\n" + \
              "root_word: " + str(self.root_word) + "\n" + \
              "origin: " + str(self.origin) + "\n" + \
              "frequency: " + str(self.frequency) + "\n" + \
              "groups: " + str(self.groups) + "\n" + \
              "idioms: " + str(self.idioms) + "\n" + \
              "}\n"

    def create_reader(self, attr: str):
        return {
            "root_word": ItemReader("Root Word"),
            "origin": ItemReader("Origin"),
            "frequency": ItemReader("Frequency"),
            "groups": ListReader("Adding groups of definitions", StructureReader(DefGroup, "Def Group")),
            "idioms": ListReader("Adding idioms", ItemReader("Idiom"))
        }[attr]
