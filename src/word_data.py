

class WordData:
    def __init__(self):
        self.word_info = None
        self.word_forms = None
        self.def_group = None
        self.idiom_group = None

    def __eq__(self, other):
        return self.word_info == other.word_info and \
            self.word_forms == other.word_forms and \
            self.def_group == other.def_group and \
            self.idiom_group == other.idiom_group
