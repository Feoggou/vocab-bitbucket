import copy

from vocabulary.entries.definition import Definition


# TODO: DefinitionParentEditor?
class DefinitionEditor:
    def rename(self, what: str, group: Definition, old: str, new: str):
        new_group = copy.deepcopy(group)

        new_items = [x if x != old else new for x in getattr(group, what)]

        setattr(new_group, what, new_items)

        return new_group
