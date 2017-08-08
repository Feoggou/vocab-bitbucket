from src import config

from src.word import Word


class WordDisplayer:
    def __init__(self, word: Word):
        self.word_name = word.root_word
        self.word_info = word.word_info
        self.word_forms = word.word_forms
        self.def_groups = word.def_groups
        self.idiom_groups = word.idiom_groups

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

        print("\n")

    def print_idiom_group(self, idiom_group):
        self.colored(idiom_group.gram_value, config.COLOR_BOLDRED)

        print(idiom_group.idiom + " = " + idiom_group.definition)

        examples = ["- " + x for x in idiom_group.examples]
        if len(examples):
            print("\n".join(examples))

        if idiom_group.notes is not None:
            print("\nNOTE: " + idiom_group.notes)

        print("\n")

    def __call__(self):
        print("\n")
        self.colored(self.word_name, config.COLOR_BOLDBLACK)
        origin_text = self.word_info.origin if self.word_info.origin is not None else "??"
        print("[origin = " + origin_text + "]")
        # NOTE: word frequency max = 5
        frequency_text = self.word_info.frequency if self.word_info.frequency is not None else "??"
        print("[frequency = " + frequency_text + "/5]\n")

        # DEF_GROUPS here
        if self.def_groups is not None:
            for group in self.def_groups:
                self.print_def_group(group)

        # IDIOM_GROUPS here
        if self.idiom_groups is not None:
            self.colored("Idioms", config.COLOR_BOLDBLACK)

            for group in self.idiom_groups:
                self.print_idiom_group(group)
