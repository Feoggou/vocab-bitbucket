from vocabulary.domain.entries.reader.list import ListReader, NotEmptyListReader
from vocabulary.domain.entries.reader.item import ItemReader
from vocabulary.domain.entries.readable import Readable

from vocabulary.domain.entries.reader.gram_value import GramValueReader
from vocabulary.domain.entries.reader.usefulness import UsefulnessReader
from vocabulary.domain.entries.reader.domain import DomainReader
from vocabulary.domain.entries.reader.parent import ParentReader
from vocabulary.domain.entries.reader.style import StyleReader
from vocabulary.domain.entries.reader.subject import SubjectReader
from vocabulary.domain.entries.reader.object import ObjectReader

import copy


# TODO: refactor & test
class Definition(Readable):
    def __init__(self, gram_value="", explanations=list(), notes="", usefulness=-1,
                 examples=list(), domains=list(), subjects=list(), objects=list(), parents=list(), styles=list()):
        Readable.__init__(self)
        self.gram_value = gram_value
        self.explanations = explanations
        self.examples = examples
        self.domains = domains
        self.subjects = subjects
        self.objects = objects
        self.parents = parents
        self.notes = notes
        self.usefulness = usefulness
        self.styles = styles

    def __str__(self):
        return "{\n" + \
               "gram_value = " + self.gram_value + "\n" + \
               "explanations = " + str(self.explanations) + "\n" + \
               "examples = " + str(self.examples) + "\n" + \
               "domains = " + str(self.domains) + "\n" + \
               "subjects = " + str(self.subjects) + "\n" + \
               "objects = " + str(self.objects) + "\n" + \
               "parents = " + str(self.parents) + "\n" + \
               "styles = " + str(self.styles) + "\n" + \
               "notes = " + str(self.notes) + "\n" + \
               "usefulness = " + str(self.usefulness) + "\n" + \
               "}\n"

    def __eq__(self, other):
        return self.gram_value == other.gram_value and \
               set(self.explanations) == set(other.explanations) and \
               set(self.examples) == set(other.examples) and \
               set(self.domains) == set(other.domains) and \
               set(self.subjects) == set(other.subjects) and \
               set(self.objects) == set(other.objects) and \
               set(self.parents) == set(other.parents) and \
               set(self.styles) == set(other.styles) and \
               self.notes == other.notes and \
               self.usefulness == other.usefulness

    @staticmethod
    def read():
        return Definition(
            subjects=SubjectReader("Subjects").read(),
            objects=ObjectReader("Objects ('is what' - not the subject, but objects)").read(),
            parents=ParentReader("Parent / Root words (answers: 'is a')").read(),
            domains=DomainReader("Domain (answers: 'in the context of')").read(),
            styles=StyleReader("Styles ('is how')").read(),

            gram_value=GramValueReader("Gram Value").read(),
            explanations=NotEmptyListReader("Explanations", ItemReader("Explanation")).read(),
            examples=ListReader("Examples", ItemReader("Example")).read(),

            notes=ItemReader("Add Notes").read(),
            usefulness=UsefulnessReader("How useful you think this def will be").read()
        )

    @staticmethod
    def _replace(container: list, old, new):
        return [x if x != old else new for x in container]

    def rename_tags(self, tags_name: str, old: str, new: str):
        new_definition = copy.deepcopy(self)

        new_items = self._replace(getattr(self, tags_name), old, new)
        setattr(new_definition, tags_name, new_items)

        return new_definition
