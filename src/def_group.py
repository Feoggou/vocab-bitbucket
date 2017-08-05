from src.list_reader import ListReader
from src.item_reader import ItemReader
from src.readable import Readable


class DefGroup(Readable):
    def __init__(self, **kwargs):
        Readable.__init__(self)
        self.gram_values = self.init_data_member(kwargs, "gram_values", [])
        self.word_forms = self.init_data_member(kwargs, "word_forms", [])
        self.definition = self.init_data_member(kwargs, "definition", "")
        self.examples = self.init_data_member(kwargs, "examples", [])
        self.categories = self.init_data_member(kwargs, "categories", [])
        self.applies_to = self.init_data_member(kwargs, "applies_to", [])
        self.similar = self.init_data_member(kwargs, "similar", [])
        self.notes = self.init_data_member(kwargs, "notes", "")
        self.usefulness = self.init_data_member(kwargs, "usefulness", -1)

    @staticmethod
    def init_data_member(kwargs, keyname: str, default_value):
        return default_value if keyname not in kwargs.keys() else kwargs[keyname]

    def __str__(self):
        return "{\n" + \
               "gram_values = " + str(self.gram_values) + "\n" + \
               "word_forms = " + str(self.word_forms) + "\n" + \
               "definition = " + self.definition + "\n" + \
               "examples = " + str(self.examples) + "\n" + \
               "categories = " + str(self.categories) + "\n" + \
               "applies_to = " + str(self.applies_to) + "\n" + \
               "similar = " + str(self.similar) + "\n" + \
               "notes = " + str(self.notes) + "\n" + \
               "usefulness = " + str(self.usefulness) + "\n" + \
               "}\n"

    def __eq__(self, other):
        return set(self.gram_values) == set(other.gram_values) and \
               set(self.word_forms) == set(other.word_forms) and \
               self.definition == other.definition and \
               set(self.examples) == set(other.examples) and \
               set(self.categories) == set(other.categories) and \
               set(self.applies_to) == set(other.applies_to) and \
               set(self.similar) == set(other.similar) and \
               self.notes == other.notes and \
               self.usefulness == other.usefulness

    def create_reader(self, attr: str):
        # TODO: "gram values" _> "gram value" and move "word forms" above.
        return {
            "gram_values": ListReader("Grammatical values", ItemReader("Gram Value")),    # will be: gram value (Item)
            "word_forms": ListReader("Word Forms", ItemReader("Word Form")),             # will NOT be
            "definition": ItemReader("Definition"),               # will be [{def, ex, categ, appl, sim, notes, usefulness}, ...]
            "examples": ListReader("Examples", ItemReader("Example")),
            "categories": ListReader("Categories", ItemReader("Category")),
            "applies_to": ListReader("Applies to", ItemReader("Applies to")),
            "similar": ListReader("Similar words (e.g. synonyms)", ItemReader("Similar/Synonym")),
            "notes": ItemReader("Have any notes? "),
            "usefulness": ItemReader("How much useful do you think this def will be?\n"
                                     "-1 - I'm clueless\n"
                                     "0 - useless\n"
                                     "1 - might fit somewhere\n"
                                     "2 - I could use it\n"
                                     "3 - I would like to use it\n"
                                     "4 - I should use this.\n"
                                     "5 - I must use this.\n"
                                     "\n")
        }[attr]
