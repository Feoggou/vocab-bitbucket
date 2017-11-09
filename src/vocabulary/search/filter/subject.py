from vocabulary.search.filter.definition import DefGroupFilter


class SubjectFilter(DefGroupFilter):
    def __init__(self, value: str):
        DefGroupFilter.__init__(self, value, lambda definition: self._value in definition.subjects)
