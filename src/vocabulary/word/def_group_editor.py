import copy

from vocabulary.groups.def_group import DefGroup


# TODO: DefGroupParentEditor?
class DefGroupEditor:
    def rename_parent(self, group: DefGroup, old: str, new: str):
        new_group = copy.deepcopy(group)

        new_parents = [x if x != old else new for x in group.parents]

        new_group.parents = new_parents

        return new_group
