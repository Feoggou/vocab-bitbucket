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
    def makestr(value):
        return str(value) if value is not None else "<?>"

    @staticmethod
    def output_colored(value, color):
        print(color + WordDisplayer.makestr(value) + config.COLOR_RESET)

    @staticmethod
    def output_if_not_none(prefix: str, value, suffix: str=""):
        if value is not None:
            print(prefix + WordDisplayer.makestr(value) + suffix)

    @staticmethod
    def output_def(definition):
        text = "o) " + WordDisplayer.makestr(definition)
        print(text)

    @staticmethod
    def output_examples(examples: list):
        formatted_examples = ["- " + WordDisplayer.makestr(x) for x in examples]
        if len(formatted_examples):
            print("\n".join(formatted_examples))

    def print_def_group(self, def_group):
        self.output_colored(def_group.gram_value, config.COLOR_BOLDRED)

        self.output_def(def_group.definition)

        self.output_examples(def_group.examples)

        self.output_if_not_none("\nNOTE: ", def_group.notes)

        print("\n")

    def print_idiom_group(self, idiom_group):
        self.output_colored(idiom_group.gram_value, config.COLOR_BOLDRED)

        print(idiom_group.idiom + " = " + self.makestr(idiom_group.definition))

        self.output_examples(idiom_group.examples)

        self.output_if_not_none("\nNOTE: ", idiom_group.notes)

        print("\n")

    def __call__(self):
        print("\n")
        self.output_colored(self.word_name, config.COLOR_BOLDBLACK)

        self.output_if_not_none("[origin = ", self.word_info.origin, "]")

        print("[frequency = " + self.makestr(self.word_info.frequency) + "/5]\n")

        # DEF_GROUPS here
        if self.def_groups is not None:
            for group in self.def_groups:
                self.print_def_group(group)

        # IDIOM_GROUPS here
        if self.idiom_groups is not None:
            self.output_colored("Idioms", config.COLOR_BOLDBLACK)

            for group in self.idiom_groups:
                self.print_idiom_group(group)
