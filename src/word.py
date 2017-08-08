

class Word:
    def __init__(self, root_word, word_info=None, word_forms=None, def_groups=None, idiom_groups=None):
        self.root_word = root_word
        self.word_info = word_info
        self.word_forms = word_forms
        self.def_groups = def_groups
        self.idiom_groups = idiom_groups

    def __eq__(self, other):
        return other is not None and self.__dict__ == other.__dict__

    def __str__(self):
        return str(self.__dict__)
