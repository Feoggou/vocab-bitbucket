from src.word_info import WordInfo
from src.def_group import DefGroup
from src import config


class WordDisplayer:
    def __init__(self, word_info: WordInfo, def_group: DefGroup):
        self.word_info = word_info
        self.def_group = def_group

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

        # DEF_GROUP here
        self.colored(", ".join(self.def_group.gram_values), config.COLOR_BOLDRED)
        self.colored("[ " + ", ".join(self.def_group.word_forms) + " ]", config.COLOR_RED)
        print("o) " + self.def_group.definition)

        examples = ["- " + x for x in self.def_group.examples]
        if len(examples):
            print("\n".join(examples))

        if len(self.def_group.notes):
            print("\nNOTE: " + self.def_group.notes)

