import unittest

from src.search_filter import *
from src.groups.def_group import DefGroup


class SearchFilterTest(unittest.TestCase):
    def test_gramValueFilter(self):
        groups = [
            DefGroup(gram_value="noun", definition="def1"),
            DefGroup(gram_value="adj", definition="def2"),
            DefGroup(gram_value="vt", definition="def3"),
        ]
        word = Word("myword", def_groups=groups)
        expected_filtered = Word("myword", def_groups=[DefGroup(gram_value="adj", definition="def2")])

        filter = GramValueFilter("adj")
        filtered_word = filter.do(word)

        self.assertEqual(filtered_word, expected_filtered)

    def test_gramValueFilter_whenFindsNoMatch_defGroupBecomesEmpty(self):
        groups = [
            DefGroup(gram_value="noun", definition="def1"),
            DefGroup(gram_value="adj", definition="def2"),
            DefGroup(gram_value="vt", definition="def3"),
        ]
        word = Word("myword", def_groups=groups)
        expected_filtered = Word("myword", def_groups=[])

        filter = GramValueFilter("adv")
        filtered_word = filter.do(word)

        self.assertEqual(filtered_word, expected_filtered)

    def test_gramValue_vb_findsBothVtAndVi(self):
        groups = [
            DefGroup(gram_value="noun", definition="def1"),
            DefGroup(gram_value="vt", definition="def2"),
            DefGroup(gram_value="vi", definition="def3"),
        ]

        filtered_groups = [
            DefGroup(gram_value="vt", definition="def2"),
            DefGroup(gram_value="vi", definition="def3"),
        ]

        word = Word("myword", def_groups=groups)
        expected_filtered = Word("myword", def_groups=filtered_groups)

        filter = GramValueFilter("vb")
        filtered_word = filter.do(word)

        self.assertEqual(filtered_word, expected_filtered)

    def test_categoriesFilter(self):
        groups = [
            DefGroup(categories=["a", "b"], definition="def1"),
            DefGroup(categories=["b", "c"], definition="def2"),
            DefGroup(categories=["c", "d"], definition="def3"),
        ]
        filtered_groups = [
            DefGroup(categories=["b", "c"], definition="def2"),
            DefGroup(categories=["c", "d"], definition="def3"),
        ]
        word = Word("myword", def_groups=groups)
        expected_filtered = Word("myword", def_groups=filtered_groups)

        filter = CategFilter("c")
        filtered_word = filter.do(word)

        self.assertEqual(filtered_word, expected_filtered)


if __name__ == "__main__":
    unittest.main()
