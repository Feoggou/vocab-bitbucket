from src.line_list_reader import LineListReader
from src.item_reader import ItemReader
from src.readable import Readable


class WordForms(Readable):
    def __init__(self, **kwargs):
        Readable.__init__(self)
        self.noun = self.init_data_member(kwargs, "noun", [])
        self.adj = self.init_data_member(kwargs, "adj", [])
        self.verb = self.init_data_member(kwargs, "verb", [])
        self.adv = self.init_data_member(kwargs, "adv", "")
        self.others = self.init_data_member(kwargs, "others", [])

    def __str__(self):
        return "{\n" + \
               "noun= " + str(self.noun) + "\n" + \
               "adj = " + str(self.adj) + "\n" + \
               "verb = " + str(self.verb) + "\n" + \
               "adv = " + self.adv + "\n" + \
               "others = " + str(self.others) + "\n" + \
               "}\n"

    def __eq__(self, other):
        return set(self.noun) == set(other.noun) and \
               set(self.adj) == set(other.adj) and \
               set(self.verb) == set(other.verb) and \
               self.adv == other.adv and \
               self.others == other.others

    def create_reader(self, attr: str):
        return {
            "noun": LineListReader("Noun (e.g. house, houses)"),
            "adj": LineListReader("Adjective (e.g. great, greater, greatest)"),
            "verb": LineListReader("Verb (e.g. eat, eats, ate, eaten, eating"),
            "adv":  ItemReader("Adverb (e.g. shyly, from adj shy)"),
            "others": LineListReader("Others"),
        }[attr]
