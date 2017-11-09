from vocabulary.groups.definition import Definition
from vocabulary.groups.derived_forms import DerivedForms


class DefGroupsMatcher:
    def __init__(self, def_groups: list):
        self._def_groups = def_groups

    @staticmethod
    def _matches(gram_value: str, def_group: Definition) -> bool:
        # If searching by "vb" (i.e. vt + vi), then find both vt-s and vi-s
        if gram_value == "vb":
            return def_group.gram_value == "vb" or def_group.gram_value == "vt" or def_group.gram_value == "vi"

        # If searching by "vt" or by "vi", find also the generic "vb" (i.e. vt + vi)
        if def_group.gram_value == "vb":
            return gram_value == "vb" or gram_value == "vt" or gram_value == "vi"

        return def_group.gram_value == gram_value

    # TODO: no unit test
    @staticmethod
    def _have(gram_value: str, forms: DerivedForms):
        if gram_value == "vt" or gram_value == "vi":
            return forms.have("verb")

        return forms.have(gram_value)

    def find_matches(self, gram_value: str, forms: DerivedForms=None):
        if self._def_groups is None:
            return None

        new_def_groups = [def_group for def_group in self._def_groups if self._matches(gram_value, def_group)]

        if len(new_def_groups):
            return new_def_groups
        else:
            if forms is not None and self._have(gram_value, forms):
                return self._def_groups
            return []
