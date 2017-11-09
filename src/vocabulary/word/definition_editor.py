import copy

from vocabulary.entries.definition import Definition


# TODO: DefinitionParentEditor?
class DefinitionEditor:
    def rename(self, what: str, definition: Definition, old: str, new: str):
        new_definition = copy.deepcopy(definition)

        new_items = [x if x != old else new for x in getattr(definition, what)]

        setattr(new_definition, what, new_items)

        return new_definition
