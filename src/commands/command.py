

class Command:
    def __init__(self, object: str=""):
        self._object = object

    @property
    def options(self):
        return None

    @property
    def object(self):
        return self._object

    def execute(self):
        raise NotImplementedError()
