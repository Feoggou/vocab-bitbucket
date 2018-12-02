

# TODO: refactor & test
class TagsResult:
    def __init__(self, tags: list):
        self._tags = tags

    def all(self):
        return sorted(self._tags)
