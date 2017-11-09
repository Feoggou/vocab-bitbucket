from vocabulary.search.filter.definition import DefGroupFilter

from vocabulary.groups.definition import Definition


class UsefulnessFilter(DefGroupFilter):
    def __init__(self, value: str):
        DefGroupFilter.__init__(self, value, self._matches)

    def _matches(self, def_group: Definition):
        if self._value == "-1" or self._value == "0":
            return def_group.usefulness == self._value

        # TODO: what if not convertible to int?
        return int(def_group.usefulness) >= int(self._value)
