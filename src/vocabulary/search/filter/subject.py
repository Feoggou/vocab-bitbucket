from vocabulary.search.filter.definition import DefGroupFilter


class SubjectFilter(DefGroupFilter):
    def __init__(self, value: str):
        DefGroupFilter.__init__(self, value, lambda def_group: self._value in def_group.subjects)
