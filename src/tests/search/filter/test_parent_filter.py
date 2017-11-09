import unittest

from vocabulary.entries.definition import Definition
from vocabulary.search.filter.parent import ParentFilter


class ParentFilterTest(unittest.TestCase):
    def test_condition_simple_doesNotExist(self):
        group = Definition(parents=["a", "b"], sense="dummy")

        have = ParentFilter("c").condition(group)

        self.assertEqual(have, False)

    def test_condition_simple_exists(self):
        group = Definition(parents=["a", "b", "c"], sense="dummy")

        have = ParentFilter("b").condition(group)

        self.assertEqual(have, True)

    def test_condition_hierarchyItem_doesNotExist(self):
        group = Definition(parents=["a1/a2/a3", "b1/b2/b3"], sense="dummy")

        have = ParentFilter("THIS").condition(group)

        self.assertEqual(have, False)

    def test_condition_hierarchyItemExists_atTheBeginning(self):
        group = Definition(parents=["a1/a2/a3", "THIS/b2/b3"], sense="dummy")

        have = ParentFilter("THIS").condition(group)

        self.assertEqual(have, True)

    def test_condition_hierarchyItemExists_inTheMiddle(self):
        group = Definition(parents=["b1/THIS/b3", "c1/c2/c3"], sense="dummy")

        have = ParentFilter("THIS").condition(group)

        self.assertEqual(have, True)

    def test_condition_hierarchyItemExists_atTheEnd(self):
        group = Definition(parents=["c1/c2/THIS", "d1/d2/d3"], sense="dummy")

        have = ParentFilter("THIS").condition(group)

        self.assertEqual(have, True)

    def test_condition_multipleHierarchyItems_doesNotExist(self):
        group = Definition(parents=["a1/THIS/a3", "IS/b2/b3"], sense="dummy")

        have = ParentFilter("THIS/IS").condition(group)

        self.assertEqual(have, False)

    def test_condition_multipleHierarchyItemsExists_atTheBeginning(self):
        group = Definition(parents=["THIS/IS/a2/a3", "THIS/b2/b3"], sense="dummy")

        have = ParentFilter("THIS/IS").condition(group)

        self.assertEqual(have, True)

    def test_condition_multipleHierarchyItemsExists_inTheMiddle(self):
        group = Definition(parents=["b1/THIS/IS/b3", "c1/c2/c3"], sense="dummy")

        have = ParentFilter("THIS/IS").condition(group)

        self.assertEqual(have, True)

    def test_condition_multipleHierarchyItemsExists_atTheEnd(self):
        group = Definition(parents=["c1/c2/THIS/IS", "d1/d2/d3"], sense="dummy")

        have = ParentFilter("THIS/IS").condition(group)

        self.assertEqual(have, True)


if __name__ == "__main__":
    unittest.main()
