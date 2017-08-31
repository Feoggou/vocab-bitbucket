

class GramValueFilter:
    def __init__(self, value: str):
        self.value = value

    def __eq__(self, other):
        return self.__dict__ == other.__dict__
