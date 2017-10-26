from vocabulary.reader.reader import Reader


class Readable:
    def __init__(self):
        pass

    def __str__(self):
        """Convert this Readable struct into a string representation

        Like, {
        a=4
        b=3
        c="something"
        d=["yes", "no"]
        }
        """
        raise NotImplementedError()

    def __eq__(self, other):
        """Compare the contents of two Readables

        Make sure that it compares contents, not references (e.g. list items, not list references)
        """
        raise NotImplementedError()

    def next_attribute(self):
        """Retrieves the name of the next attribute to read"""
        raise NotImplementedError()

    def create_reader(self, attr: str) -> Reader:
        """Crete a reader that can use the builtin "input" function to fill the value for the named attribute of this
        data structure.
        """
        raise NotImplementedError()

    @staticmethod
    def read():
        """Creates the Readable object by reading it from CLI."""
        raise NotImplementedError()

    @staticmethod
    def init_data_member(kwargs, keyname: str, default_value):
        return default_value if keyname not in kwargs.keys() else kwargs[keyname]