

class WordInfo:
    def __init__(self):
        self.word = ""
        self.origin = ""
        self.frequency = 4
        self.groups = []
        self.idioms = []

    def __eq__(self, other):
        return self.word == other.word and \
               self.origin == other.origin and \
               self.frequency == other.frequency and \
               sorted(self.groups) == sorted(other.groups) and \
               sorted(self.idioms) == sorted(other.idioms)
