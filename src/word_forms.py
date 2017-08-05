from src.list_reader import ListReader
from src.item_reader import ItemReader
from src.readable import Readable


class WordForms(Readable):
    def __init__(self, **kwargs):
        Readable.__init__(self)
        self.noun = self.init_data_member(kwargs, "noun", [])
        self.art = self.init_data_member(kwargs, "art", "")
        self.adj = self.init_data_member(kwargs, "adj", [])
        self.pron = self.init_data_member(kwargs, "pron", "")
        self.num = self.init_data_member(kwargs, "num", "")
        self.verb = self.init_data_member(kwargs, "verb", [])
        self.adv = self.init_data_member(kwargs, "adv", "")
        self.prep = self.init_data_member(kwargs, "prep", "")
        self.conj = self.init_data_member(kwargs, "conj", "")
        self.interj = self.init_data_member(kwargs, "interj", "")

    def __str__(self):
        return "{\n" + \
               "noun= " + str(self.noun) + "\n" + \
               "art = " + self.art + "\n" + \
               "adj = " + str(self.adj) + "\n" + \
               "pron = " + self.pron + "\n" + \
               "num = " + self.num + "\n" + \
               "verb = " + str(self.verb) + "\n" + \
               "adv = " + self.adv + "\n" + \
               "prep = " + self.prep + "\n" + \
               "conj = " + self.conj + "\n" + \
               "interj = " + self.interj + "\n" + \
               "}\n"

    def __eq__(self, other):
        return set(self.noun) == set(other.noun) and \
               self.art == other.art and \
               set(self.adj) == set(other.adj) and \
               self.pron == other.pron and \
               self.num == other.num and \
               set(self.verb) == set(other.verb) and \
               self.adv == other.adv and \
               self.prep == other.prep and \
               self.conj == other.conj and \
               self.interj == other.interj

    def create_reader(self, attr: str):
        return {
            "noun": ListReader("Noun (e.g. house, houses)", ItemReader("Noun")),
            "art": ItemReader("Article"),
            "adj": ListReader("Adjective (e.g. great, greater, greatest)", ItemReader("Adjective")),
            "pron": ItemReader("Pronoun"),
            "num": ItemReader("Numeral"),
            "verb": ListReader("Verb (e.g. eat, eats, ate, eaten, eating", ItemReader("Verb")),
            "adv":  ItemReader("Adjective (e.g. shyly, from adj shy)"),
            "prep": ItemReader("Preposition"),
            "conj": ItemReader("Conjunction"),
            "interj": ItemReader("Interjection"),
        }[attr]
