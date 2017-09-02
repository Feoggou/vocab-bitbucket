

class Command:
    def __init__(self, obj: str="", opts: dict=None):
        self._object = obj
        self._options = opts

    @property
    def options(self):
        return self._options

    @property
    def object(self):
        return self._object

    def execute(self):
        raise NotImplementedError()
