from vocabulary.search.filter.def_group import DefGroupFilter

from vocabulary.tag.parent_catalog import ParentHierarchy

from vocabulary.groups.def_group import DefGroup


class ParentFilter(DefGroupFilter):
    def __init__(self, value: str):
        DefGroupFilter.__init__(self, value, self.condition)

    def condition(self, def_group: DefGroup) -> bool:
        for parent in def_group.parents:
            if ParentHierarchy(parent).have_sequence(self._value):
                return True

        return False
