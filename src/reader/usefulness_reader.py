from src.reader.item_reader import ItemReader


class UsefulnessReader(ItemReader):
    def __init__(self, msg):
        ItemReader.__init__(self, msg)

    def read(self):
        valid_values = {
            "-1": "I'm clueless",
            "0": "Useless",
            "1": "It might fit somewhere",
            "2": "I could use it",
            "3": "I'd like to use it",
            "4": "I SHOULD use this",
            "5": "I MUST use this"
        }

        mylist = ["{} - {}".format(x, valid_values[x]) for x in valid_values]
        value = None

        while value not in valid_values:
            print("\nValid values: ")
            print("\n".join(mylist))

            value = super().read()

        return value
