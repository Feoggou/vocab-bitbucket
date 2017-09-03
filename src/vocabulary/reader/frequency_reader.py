from ..reader.item_reader import ItemReader


class FrequencyReader(ItemReader):
    def __init__(self, msg):
        ItemReader.__init__(self, msg)

    def read(self):
        valid_values = {
            "-1": "Have no idea (not mentioned?)",
            "0": "Unused (i.e. arhaic)",
            "1": "1/5 (Used rarely - in bottom 50% of used)",
            "2": "2/5 (Used occasionally - in top 30K)",
            "3": "3/5 (Common - in top 10K)",
            "4": "4/5 (Very common - in top 4K)",
            "5": "5/5 (Extremely common - in top 1K)"
        }

        mylist = ["{} - {}".format(x, valid_values[x]) for x in valid_values]
        value = None

        while value not in valid_values:
            print("\nValid values: ")
            print("\n".join(mylist))

            value = super().read()

        return value
