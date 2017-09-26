from ..reader.list_reader import ListReader
from ..reader.item_reader import ItemReader
from ..groups.readable import Readable

from ..reader.gram_value_reader import GramValueReader
from ..reader.non_empty_reader import NonEmptyReader
from ..reader.usefulness_reader import UsefulnessReader
from ..reader.categories_reader import CategReader
from ..reader.similar_reader import SimilarReader
from ..reader.applies_reader import AppliesReader


class DefGroup(Readable):
    def __init__(self, gram_value="", definition="", notes="", usefulness=-1,
                 examples=[], categories=[], applies_to=[], similar=[]):
        Readable.__init__(self)
        self.gram_value = gram_value
        self.definition = definition
        self.examples = examples
        self.categories = categories
        self.applies_to = applies_to
        self.similar = similar
        self.notes = notes
        self.usefulness = usefulness

    def __str__(self):
        return "{\n" + \
               "gram_value = " + self.gram_value + "\n" + \
               "definition = " + self.definition + "\n" + \
               "examples = " + str(self.examples) + "\n" + \
               "categories = " + str(self.categories) + "\n" + \
               "applies_to = " + str(self.applies_to) + "\n" + \
               "similar = " + str(self.similar) + "\n" + \
               "notes = " + str(self.notes) + "\n" + \
               "usefulness = " + str(self.usefulness) + "\n" + \
               "}\n"

    def __eq__(self, other):
        return self.gram_value == other.gram_value and \
               self.definition == other.definition and \
               set(self.examples) == set(other.examples) and \
               set(self.categories) == set(other.categories) and \
               set(self.applies_to) == set(other.applies_to) and \
               set(self.similar) == set(other.similar) and \
               self.notes == other.notes and \
               self.usefulness == other.usefulness

    def next_attribute(self):
        yield "applies_to"
        yield "similar"
        yield "categories"

        yield "gram_value"
        yield "definition"
        yield "examples"

        yield "notes"
        yield "usefulness"

    def create_reader(self, attr: str):
        return {
            "gram_value": GramValueReader("Gram Value"),
            "definition": NonEmptyReader("Definition"),
            "examples": ListReader("Examples", ItemReader("Example")),
            "categories": CategReader("Context (answers: 'in the context of')"),
            "applies_to": AppliesReader("Applies to"),
            "similar": SimilarReader("Parent / Root words (answers: 'is a')"),
            "notes": ItemReader("Add Notes"),
            "usefulness": UsefulnessReader("How useful you think this def will be")
        }[attr]
