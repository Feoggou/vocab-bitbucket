import copy

from vocabulary.groups.def_group import DefGroup


# TODO: DefGroupParentEditor?
class DefGroupEditor:
    def rename(self, what: str, group: DefGroup, old: str, new: str):
        new_group = copy.deepcopy(group)

        new_items = [x if x != old else new for x in getattr(group, what)]

        setattr(new_group, what, new_items)

        return new_group
