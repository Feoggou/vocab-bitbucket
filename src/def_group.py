from src.list_reader import ListReader
from src.line_list_reader import LineListReader
from src.item_reader import ItemReader
from src.readable import Readable

from src.gram_value_reader import GramValueReader
from src.non_empty_reader import NonEmptyReader
from src.usefulness_reader import UsefulnessReader


class DefGroup(Readable):
    def __init__(self, **kwargs):
        Readable.__init__(self)
        self.gram_value = self.init_data_member(kwargs, "gram_value", "")
        self.definition = self.init_data_member(kwargs, "definition", "")
        self.examples = self.init_data_member(kwargs, "examples", [])
        self.categories = self.init_data_member(kwargs, "categories", [])
        self.applies_to = self.init_data_member(kwargs, "applies_to", [])
        self.similar = self.init_data_member(kwargs, "similar", [])
        self.notes = self.init_data_member(kwargs, "notes", "")
        self.usefulness = self.init_data_member(kwargs, "usefulness", -1)

    def __str__(self):
        # str(self.__dict__)
        return "{\n" + \
               "gram_value = " + self.gram_value + "\n" + \
               "definition = " + self.definition + "\n" + \
               "examples = " + str(self.examples) + "\n" + \
               "categories = " + str(self.categories) + "\n" + \
               "applies_to = " + str(self.applies_to) + "\n" + \
               "similar = " + str(self.similar) + "\n" + \
               "notes = " + str(self.notes) + "\n" + \
               "usefulness = " + str(self.usefulness) + "\n" + \
               "}\n"

    def __eq__(self, other):
        return self.gram_value == other.gram_value and \
               self.definition == other.definition and \
               set(self.examples) == set(other.examples) and \
               set(self.categories) == set(other.categories) and \
               set(self.applies_to) == set(other.applies_to) and \
               set(self.similar) == set(other.similar) and \
               self.notes == other.notes and \
               self.usefulness == other.usefulness

    def create_reader(self, attr: str):
        return {
            "gram_value": GramValueReader("Gram Value"),
            "definition": NonEmptyReader("Definition"),
            "examples": ListReader("Examples", ItemReader("Example")),
            "categories": LineListReader("Categories"),
            "applies_to": LineListReader("Applies to"),
            "similar": LineListReader("Similar words (e.g. synonyms)"),
            "notes": ItemReader("Add Notes"),
            "usefulness": UsefulnessReader("How much useful do you think this def will be?\n"
                                           "-1 - I'm clueless\n"
                                           "0 - useless\n"
                                           "1 - might fit somewhere\n"
                                           "2 - I could use it\n"
                                           "3 - I would like to use it\n"
                                           "4 - I should use this.\n"
                                           "5 - I must use this.\n"
                                           "\n")
        }[attr]
