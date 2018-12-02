from vocabulary.domain.entries.reader.derived_forms_item_reader import DerivedFormsItemReader
from vocabulary.domain.entries.readable import Readable


# TODO: refactor & test
class DerivedForms(Readable):
    def __init__(self, noun="no", adj="no", verb="no", adv="no", others="no"):
        Readable.__init__(self)
        self.noun = noun
        self.adj = adj
        self.verb = verb
        self.adv = adv
        self.others = others

    def __str__(self):
        return "{\n" + \
               "noun= " + self.noun + "\n" + \
               "adj = " + self.adj + "\n" + \
               "verb = " + self.verb + "\n" + \
               "adv = " + self.adv + "\n" + \
               "others = " + self.others + "\n" + \
               "}\n"

    def __eq__(self, other):
        return self.noun == other.noun and \
               self.adj == other.adj and \
               self.verb == other.verb and \
               self.adv == other.adv and \
               self.others == other.others

    def get(self):
        result = set()
        if len(self.noun):
            result.update(self.noun)

        if len(self.adj):
            result.update(self.adj)

        if len(self.verb):
            result.update(self.verb)

        if len(self.adv):
            result.update(self.adv)

        if len(self.others):
            result.update(self.others)

        return result

    def have(self, gram_value: str) -> bool:
        switch = {
            "noun": self.noun == "yes",
            "adj": self.adj == "yes",
            "verb": self.verb == "yes",
            "adv": self.adv == "yes",
            "others": self.others == "yes",
        }

        return switch.get(gram_value, False)

    @staticmethod
    def read():
        return DerivedForms(
            noun=DerivedFormsItemReader("Have noun").read(),
            adj=DerivedFormsItemReader("Have adj").read(),
            verb=DerivedFormsItemReader("Have verb").read(),
            adv=DerivedFormsItemReader("Have adv").read(),
            others=DerivedFormsItemReader("Have other").read()
        )