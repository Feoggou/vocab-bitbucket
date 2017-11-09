from vocabulary.search.filter.definition import DefGroupFilter

from vocabulary.tag.parent_catalog import ParentHierarchy

from vocabulary.groups.definition import Definition


class ParentFilter(DefGroupFilter):
    def __init__(self, value: str):
        DefGroupFilter.__init__(self, value, self.condition)

    def condition(self, def_group: Definition) -> bool:
        for parent in def_group.parents:
            if ParentHierarchy(parent).have_sequence(self._value):
                return True

        return False
