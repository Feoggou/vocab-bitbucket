from vocabulary.search.filter.def_group import DefGroupFilter


class AppliesToFilter(DefGroupFilter):
    def __init__(self, value: str):
        DefGroupFilter.__init__(self, value, lambda def_group: self._value in def_group.applies_to)
