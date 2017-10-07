import unittest

from vocabulary.groups.def_group import DefGroup
from vocabulary.search.filter.parent import ParentFilter


class ParentFilterTest(unittest.TestCase):
    def test_condition_simple_doesNotExist(self):
        group = DefGroup(parents=["a", "b"], definition="dummy")

        have = ParentFilter("c").condition(group)

        self.assertEqual(have, False)

    def test_condition_simple_exists(self):
        group = DefGroup(parents=["a", "b", "c"], definition="dummy")

        have = ParentFilter("b").condition(group)

        self.assertEqual(have, True)

    def test_condition_hierarchyItem_doesNotExist(self):
        group = DefGroup(parents=["a1/a2/a3", "b1/b2/b3"], definition="dummy")

        have = ParentFilter("THIS").condition(group)

        self.assertEqual(have, False)

    def test_condition_hierarchyItemExists_atTheBeginning(self):
        group = DefGroup(parents=["a1/a2/a3", "THIS/b2/b3"], definition="dummy")

        have = ParentFilter("THIS").condition(group)

        self.assertEqual(have, True)

    def test_condition_hierarchyItemExists_inTheMiddle(self):
        group = DefGroup(parents=["b1/THIS/b3", "c1/c2/c3"], definition="dummy")

        have = ParentFilter("THIS").condition(group)

        self.assertEqual(have, True)

    def test_condition_hierarchyItemExists_atTheEnd(self):
        group = DefGroup(parents=["c1/c2/THIS", "d1/d2/d3"], definition="dummy")

        have = ParentFilter("THIS").condition(group)

        self.assertEqual(have, True)

    def test_condition_multipleHierarchyItems_doesNotExist(self):
        group = DefGroup(parents=["a1/THIS/a3", "IS/b2/b3"], definition="dummy")

        have = ParentFilter("THIS/IS").condition(group)

        self.assertEqual(have, False)

    def test_condition_multipleHierarchyItemsExists_atTheBeginning(self):
        group = DefGroup(parents=["THIS/IS/a2/a3", "THIS/b2/b3"], definition="dummy")

        have = ParentFilter("THIS/IS").condition(group)

        self.assertEqual(have, True)

    def test_condition_multipleHierarchyItemsExists_inTheMiddle(self):
        group = DefGroup(parents=["b1/THIS/IS/b3", "c1/c2/c3"], definition="dummy")

        have = ParentFilter("THIS/IS").condition(group)

        self.assertEqual(have, True)

    def test_condition_multipleHierarchyItemsExists_atTheEnd(self):
        group = DefGroup(parents=["c1/c2/THIS/IS", "d1/d2/d3"], definition="dummy")

        have = ParentFilter("THIS/IS").condition(group)

        self.assertEqual(have, True)


if __name__ == "__main__":
    unittest.main()
