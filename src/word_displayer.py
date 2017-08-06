from src.word_info import WordInfo
from src.def_group import DefGroup
from src import config


class WordDisplayer:
    def __init__(self, word_info: WordInfo, def_group: DefGroup, word_forms, idiom_group):
        self.word_info = word_info
        self.def_group = def_group
        self.idiom_group = idiom_group

    @staticmethod
    def colored(text: str, color):
        print(color + text + config.COLOR_RESET)

    def print_def_group(self, def_group):
        self.colored(def_group.gram_value, config.COLOR_BOLDRED)
        print("o) " + def_group.definition)

        examples = ["- " + x for x in def_group.examples]
        if len(examples):
            print("\n".join(examples))

        if def_group.notes is not None:
            print("\nNOTE: " + def_group.notes)

    def print_idiom_group(self, idiom_group):
        self.colored(idiom_group.gram_value, config.COLOR_BOLDRED)

        print(self.idiom_group.idiom + " = " + idiom_group.definition)

        examples = ["- " + x for x in idiom_group.examples]
        if len(examples):
            print("\n".join(examples))

        if idiom_group.notes is not None:
            print("\nNOTE: " + idiom_group.notes)

    def __call__(self):
        print("\n")
        self.colored(self.word_info.root_word, config.COLOR_BOLDBLACK)
        origin_text = self.word_info.origin if self.word_info.origin is not None else "??"
        print("[origin = " + origin_text + "]")
        # NOTE: word frequency max = 5
        frequency_text = self.word_info.frequency if self.word_info.frequency is not None else "??"
        print("[frequency = " + frequency_text + "/5]\n")

        # DEF_GROUP here
        self.print_def_group(self.def_group)

        print("\n")

        # IDIOM_GROUP here
        self.colored("Idioms", config.COLOR_BOLDBLACK)
        self.print_idiom_group(self.idiom_group)
