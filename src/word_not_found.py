

class WordNotFoundError(Exception):
    def __init__(self, word_name: str):
        self.word_name = word_name
