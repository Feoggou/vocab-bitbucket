from ..reader.derived_forms import DerivedFormsItemReader
from ..groups.readable import Readable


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

    def next_attribute(self):
        yield "noun"
        yield "adj"
        yield "verb"
        yield "adv"
        yield "others"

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

    def create_reader(self, attr: str):
        return {
            "noun": DerivedFormsItemReader("Have noun"),
            "adj": DerivedFormsItemReader("Have adj"),
            "verb": DerivedFormsItemReader("Have verb"),
            "adv":  DerivedFormsItemReader("Have adv"),
            "others": DerivedFormsItemReader("Have other"),
        }[attr]
