from vocabulary.reader.list import ListReader
from vocabulary.reader.item import ItemReader
from vocabulary.groups.readable import Readable

from vocabulary.reader.gram_value import GramValueReader
from vocabulary.reader.not_empty_item import NotEmptyItemReader
from vocabulary.reader.usefulness import UsefulnessReader
from vocabulary.reader.category import CategoryReader
from vocabulary.reader.parent import ParentReader
from vocabulary.reader.style import StyleReader
from vocabulary.reader.applies import AppliesReader


class DefGroup(Readable):
    def __init__(self, gram_value="", definition="", notes="", usefulness=-1,
                 examples=list(), categories=list(), applies_to=list(), parents=list(), styles=list()):
        Readable.__init__(self)
        self.gram_value = gram_value
        self.definition = definition
        self.examples = examples
        self.categories = categories
        self.applies_to = applies_to
        self.parents = parents
        self.notes = notes
        self.usefulness = usefulness
        self.styles = styles

    def __str__(self):
        return "{\n" + \
               "gram_value = " + self.gram_value + "\n" + \
               "definition = " + self.definition + "\n" + \
               "examples = " + str(self.examples) + "\n" + \
               "categories = " + str(self.categories) + "\n" + \
               "applies_to = " + str(self.applies_to) + "\n" + \
               "parents = " + str(self.parents) + "\n" + \
               "styles = " + str(self.styles) + "\n" + \
               "notes = " + str(self.notes) + "\n" + \
               "usefulness = " + str(self.usefulness) + "\n" + \
               "}\n"

    def __eq__(self, other):
        return self.gram_value == other.gram_value and \
               self.definition == other.definition and \
               set(self.examples) == set(other.examples) and \
               set(self.categories) == set(other.categories) and \
               set(self.applies_to) == set(other.applies_to) and \
               set(self.parents) == set(other.parents) and \
               set(self.styles) == set(other.styles) and \
               self.notes == other.notes and \
               self.usefulness == other.usefulness

    def next_attribute(self):
        yield "applies_to"
        yield "parents"
        yield "styles"
        yield "categories"

        yield "gram_value"
        yield "definition"
        yield "examples"

        yield "notes"
        yield "usefulness"

    def create_reader(self, attr: str):
        return {
            "gram_value": GramValueReader("Gram Value"),
            "definition": NotEmptyItemReader("Definition"),
            "examples": ListReader("Examples", ItemReader("Example")),
            "categories": CategoryReader("Context (answers: 'in the context of')"),
            "applies_to": AppliesReader("Applies to"),
            "parents": ParentReader("Parent / Root words (answers: 'is a')"),
            "styles": StyleReader("Style ('is how')"),
            "notes": ItemReader("Add Notes"),
            "usefulness": UsefulnessReader("How useful you think this def will be")
        }[attr]
