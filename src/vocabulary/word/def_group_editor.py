import copy

from vocabulary.groups.def_group import DefGroup


class DefGroupEditor:
    def rename_parent(self, group: DefGroup, old: str, new: str):
        new_group = copy.deepcopy(group)

        new_parents = [x if x != old else new for x in group.parent]

        new_group.parent = new_parents

        return new_group
