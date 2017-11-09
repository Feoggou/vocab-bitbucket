from vocabulary.search.filter.definition import DefGroupFilter

from vocabulary.tag.parent_catalog import ParentHierarchy

from vocabulary.groups.definition import Definition


class ParentFilter(DefGroupFilter):
    def __init__(self, value: str):
        DefGroupFilter.__init__(self, value, self.condition)

    def condition(self, definition: Definition) -> bool:
        for parent in definition.parents:
            if ParentHierarchy(parent).have_sequence(self._value):
                return True

        return False
