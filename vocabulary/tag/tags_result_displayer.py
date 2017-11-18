from vocabulary.tag.tags_result import TagsResult


class TagsResultDisplayer:
    def __init__(self, result: TagsResult):
        self._result = result

    def __call__(self):
        text = "\n".join(self._result.all())

        print(text, "\n")
