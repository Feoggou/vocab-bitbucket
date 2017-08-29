

class Command:
    @property
    def options(self):
        return None

    @property
    def what(self):
        return None

    def execute(self):
        raise NotImplementedError()
