

class WordData:
    def __init__(self, word_info=None, word_forms=None, def_group=None, idiom_group=None):
        self.word_info = word_info
        self.word_forms = word_forms
        self.def_group = def_group
        self.idiom_group = idiom_group

    def __eq__(self, other):
        return self.word_info == other.word_info and \
            self.word_forms == other.word_forms and \
            self.def_group == other.def_group and \
            self.idiom_group == other.idiom_group
