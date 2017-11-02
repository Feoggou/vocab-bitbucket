import unittest

from vocabulary.groups.def_group import DefGroup
from vocabulary.word.word import Word

from vocabulary.search.filter.object import ObjectFilter


class ObjectFilterTest(unittest.TestCase):
    def test_objectFilter(self):
        groups = [
            DefGroup(objects=["a", "b"], definition="def1"),
            DefGroup(objects=["b", "c"], definition="def2"),
            DefGroup(objects=["c", "d"], definition="def3"),
        ]
        filtered_groups = [
            DefGroup(objects=["b", "c"], definition="def2"),
            DefGroup(objects=["c", "d"], definition="def3"),
        ]
        word = Word("myword", def_groups=groups)
        expected_filtered = Word("myword", def_groups=filtered_groups)

        filter = ObjectFilter("c")
        filtered_word = filter.do(word)

        self.assertEqual(filtered_word, expected_filtered)


if __name__ == "__main__":
    unittest.main()
