from src.word_info import WordInfo
from src import config


class WordDisplayer:
    def __init__(self, word_info: WordInfo):
        self.word_info = word_info

    @staticmethod
    def colored(text: str, color):
        print(color + text + config.COLOR_RESET)

    def __call__(self):
        print("\n")
        self.colored(self.word_info.root_word, config.COLOR_BOLDBLACK)
        print("[origin = " + self.word_info.origin + "]")
        # NOTE: word frequency max = 5
        print("[frequency = " + self.word_info.frequency + "/5]")
        print("\n")

