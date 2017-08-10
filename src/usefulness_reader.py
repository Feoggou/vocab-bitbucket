from src.item_reader import ItemReader


class UsefulnessReader(ItemReader):
    def __init__(self, msg):
        ItemReader.__init__(self, msg)

    def read(self):
        valid_values = ["-1", "0", "1", "2", "3", "4", "5"]
        # str_values = [str(x) for x in valid_values]

        print("Either of - ", ", ".join(valid_values))
        value = None

        while value not in valid_values:
            value = super().read()

        return value
