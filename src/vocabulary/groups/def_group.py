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
from vocabulary.reader.object import ObjectReader


class DefGroup(Readable):
    def __init__(self, gram_value="", definition="", notes="", usefulness=-1,
                 examples=list(), categories=list(), applies_to=list(), objects=list(), parents=list(), styles=list()):
        Readable.__init__(self)
        self.gram_value = gram_value
        self.definition = definition
        self.examples = examples
        self.categories = categories
        self.applies_to = applies_to
        self.objects = objects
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
               "objects = " + str(self.objects) + "\n" + \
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
               set(self.objects) == set(other.objects) and \
               set(self.parents) == set(other.parents) and \
               set(self.styles) == set(other.styles) and \
               self.notes == other.notes and \
               self.usefulness == other.usefulness

    @staticmethod
    def read():
        return DefGroup(
            applies_to=AppliesReader("Applies to").read(),
            parents=ParentReader("Parent / Root words (answers: 'is a')").read(),
            styles=StyleReader("Style ('is how')").read(),
            objects=ObjectReader("Object ('is what' - not the subject, but objects)").read(),
            categories=CategoryReader("Context (answers: 'in the context of')").read(),

            gram_value=GramValueReader("Gram Value").read(),
            definition=NotEmptyItemReader("Definition").read(),
            examples=ListReader("Examples", ItemReader("Example")).read(),

            notes=ItemReader("Add Notes").read(),
            usefulness=UsefulnessReader("How useful you think this def will be").read()
        )
