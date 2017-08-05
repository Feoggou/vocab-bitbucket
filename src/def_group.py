

class DefGroup:
    def __init__(self):
        self.gram_values = []
        self.word_forms = []
        self.definition = []
        self.examples = []
        self.categories = []
        self.applies_to = []
        self.similar = []
        self.notes = ""
        self.usefulness = -1

    def __str__(self):
        return "{\n" + \
               "gram_values = " + str(self.gram_values) + "\n" + \
               "word_forms = " + str(self.word_forms) + "\n"  \
               "definition = " + str(self.definition) + "\n" + \
               "examples = " + str(self.examples) + "\n" + \
               "categories = " + str(self.categories) + "\n" + \
               "applies_to = " + str(self.applies_to) + "\n" + \
               "similar = " + str(self.similar) + "\n" + \
               "notes = " + str(self.notes) + "\n" \
               "usefulness = " + str(self.usefulness) + "\n" \
               "}\n"

    def __eq__(self, other):
        return set(self.gram_values) == set(other.gram_values) and \
               set(self.word_forms) == set(other.word_forms) and \
               set(self.definition) == set(other.definition) and \
               set(self.examples) == set(other.examples) and \
               set(self.categories) == set(other.categories) and \
               set(self.applies_to) == set(other.applies_to) and \
               set(self.similar) == set(other.similar) and \
               self.notes == other.notes and \
               self.usefulness == other.usefulness

    def get_prompt_msg(self, attr: str):
        # TODO: "gram values" _> "gram value" and move "word forms" above.
        return {
            "gram_values": "Grammatical values... ",    # will be: gram value (Item)
            "word_forms": "Word Forms... ",             # will NOT be
            "definition": "Definition: ",               # will be [{def, ex, categ, appl, sim, notes, usefulness}, ...]
            "examples": "Examples... ",
            "categories": "Categories...",
            "applies_to": "Applies to... ",
            "similar": "Similar words (e.g. synonyms)... ",
            "notes": "Have any notes? ",
            "usefulness": "How much useful do you think this def will be?\n"
                          "-1 - I'm clueless\n"
                          "0 - useless\n"
                          "1 - might fit somewhere\n"
                          "2 - I could use it\n"
                          "3 - I would like to use it\n"
                          "4 - I should use this.\n"
                          "5 - I must use this.\n"
                          "\n"
        }[attr]
