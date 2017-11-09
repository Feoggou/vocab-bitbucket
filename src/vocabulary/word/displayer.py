from vocabulary import config

from vocabulary.word.word import Word
from vocabulary.tag.parent_catalog import ParentHierarchy
from vocabulary.groups.definition import Definition


class WordDisplayer:
    def __init__(self, word: Word):
        self._word_name = word.word_name
        self._word_info = word.word_info
        self._derived_forms = word.derived_forms
        self._definitions = word.definitions
        self._idiom_groups = word.idiom_groups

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
    def output_sense(sense):
        text = "o) " + WordDisplayer.makestr(sense)
        print(text)

    @staticmethod
    def output_examples(examples: list):
        formatted_examples = ["- " + WordDisplayer.makestr(x) for x in examples]
        if len(formatted_examples):
            print("\n".join(formatted_examples))

    @staticmethod
    def output_parents(parents: list):
        if len(parents) == 0:
           return

        parents_text = "; ".join([ParentHierarchy(item).last_parent for item in parents])

        WordDisplayer.output_colored("[parents: {}]".format(parents_text), color=config.COLOR_YELLOW)

    @staticmethod
    def output_styles(styles: list):
        if len(styles) == 0:
            return

        styles_text = "; ".join(styles)

        WordDisplayer.output_colored("[styles: {}]".format(styles_text), color=config.COLOR_YELLOW)

    @staticmethod
    def output_objects(objects: list):
        if len(objects) == 0:
            return

        objects_text = "; ".join(objects)

        WordDisplayer.output_colored("[objects: {}]".format(objects_text), color=config.COLOR_YELLOW)

    @staticmethod
    def output_subjects(subjects: list):
        if len(subjects) == 0:
            return

        subjects_text = "; ".join(subjects)

        WordDisplayer.output_colored("[subjects: {}]".format(subjects_text), color=config.COLOR_YELLOW)

    @staticmethod
    def output_domains(domains: list):
        if len(domains) == 0:
            return

        domains_text = "; ".join(domains)

        WordDisplayer.output_colored("[domains: {}]".format(domains_text), color=config.COLOR_YELLOW)

    def print_definition(self, definition: Definition):
        self.output_colored(definition.gram_value, config.COLOR_BOLDRED)

        self.output_parents(definition.parents)
        self.output_styles(definition.styles)
        self.output_subjects(definition.subjects)
        self.output_objects(definition.objects)
        self.output_domains(definition.domains)

        self.output_sense(definition.sense)
        self.output_examples(definition.examples)

        self.output_if_not_none("\nNOTE: ", definition.notes)

        print("\n")

    def print_idiom_group(self, idiom_group):
        self.output_colored(idiom_group.gram_value, config.COLOR_BOLDRED)

        self.output_parents(idiom_group.parents)
        self.output_styles(idiom_group.styles)
        self.output_subjects(idiom_group.subjects)
        self.output_objects(idiom_group.objects)
        self.output_domains(idiom_group.domains)

        print(idiom_group.expression + " = " + self.makestr(idiom_group.sense))

        self.output_examples(idiom_group.examples)

        self.output_if_not_none("\nNOTE: ", idiom_group.notes)

        print("\n")

    def __call__(self):
        print("\n")
        self.output_colored(self._word_name, config.COLOR_BOLDBLACK)

        self.output_if_not_none("[origin = ", self._word_info.origin, "]")

        print("[frequency = " + self.makestr(self._word_info.frequency) + "/5]\n")

        # DEFINITIONS here
        if self._definitions is not None:
            for group in self._definitions:
                self.print_definition(group)

        # IDIOM_GROUPS here
        if self._idiom_groups is not None:
            self.output_colored("Idioms", config.COLOR_BOLDBLACK)

            for group in self._idiom_groups:
                self.print_idiom_group(group)
