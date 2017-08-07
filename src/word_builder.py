

class WordBuilder:
    def build_info(self, json_object: dict):
        raise NotImplementedError()

    def build_forms(self, json_object: dict):
        raise NotImplementedError()

    def build_def_groups(self, json_object: dict):
        raise NotImplementedError()

    def build_idiom_groups(self, json_object: dict):
        raise NotImplementedError()
