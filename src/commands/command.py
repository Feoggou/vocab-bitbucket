

class Command:
    def __init__(self, object: str=""):
        self._object = object
        self._options = None

    @property
    def options(self):
        return self._options

    @property
    def object(self):
        return self._object

    def execute(self):
        raise NotImplementedError()
