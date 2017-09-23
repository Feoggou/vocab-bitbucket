from ..reader.derived_forms_reader import DerivedFormsReader
from ..groups.readable import Readable


class DerivedForms(Readable):
    def __init__(self, **kwargs):
        Readable.__init__(self)
        self.noun = self.init_data_member(kwargs, "noun", [])
        self.adj = self.init_data_member(kwargs, "adj", [])
        self.verb = self.init_data_member(kwargs, "verb", [])
        self.adv = self.init_data_member(kwargs, "adv", [])
        self.others = self.init_data_member(kwargs, "others", [])

    def __str__(self):
        return "{\n" + \
               "noun= " + str(self.noun) + "\n" + \
               "adj = " + str(self.adj) + "\n" + \
               "verb = " + str(self.verb) + "\n" + \
               "adv = " + str(self.adv) + "\n" + \
               "others = " + str(self.others) + "\n" + \
               "}\n"

    def __eq__(self, other):
        return set(self.noun) == set(other.noun) and \
               set(self.adj) == set(other.adj) and \
               set(self.verb) == set(other.verb) and \
               set(self.adv) == set(other.adv) and \
               set(self.others) == set(other.others)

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

    def create_reader(self, attr: str):
        return {
            "noun": DerivedFormsReader("Have noun"),
            "adj": DerivedFormsReader("Have adj"),
            "verb": DerivedFormsReader("Have verb"),
            "adv":  DerivedFormsReader("Have adv"),
            "others": DerivedFormsReader("Have other"),
        }[attr]
