

class WordData:
    def __init__(self, root_word, word_info=None, word_forms=None, def_group=None, idiom_group=None):
        self.root_word = root_word
        self.word_info = word_info
        self.word_forms = word_forms
        self.def_group = def_group
        self.idiom_group = idiom_group

    def __eq__(self, other):
        return other is not None and self.__dict__ == other.__dict__

    def __str__(self):
        return str(self.__dict__)
