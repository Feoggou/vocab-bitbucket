import unittest
from unittest.mock import patch

from vocabulary.groups.def_group import *


class DefGroupTest(unittest.TestCase):
    @patch.object(UsefulnessReader, "read")
    @patch.object(ItemReader, "read")
    @patch.object(StyleReader, "read")
    @patch.object(ObjectReader, "read")
    @patch.object(ParentReader, "read")
    @patch.object(SubjectReader, "read")
    @patch.object(CategoryReader, "read")
    @patch.object(ListReader, "read")
    @patch.object(NotEmptyItemReader, "read")
    @patch.object(GramValueReader, "read")
    def test_defgroup(self, mock_gram, mock_definition, mock_examples, mock_categ,
                      mock_subject, mock_parent, mock_object, mock_style, mock_notes, mock_usefulness):

        expected_group = DefGroup(gram_value="verb", definition="my def", notes="my notes", usefulness=3,
                                  examples=["ex1", "ex2"], categories=["c1", "c2"], subjects=["subj1", "subj2"],
                                  objects=["obj1", "obj2"], parents=["p1"], styles=["s1", "s2", "s3"])

        mock_gram.return_value = expected_group.gram_value
        mock_definition.return_value = expected_group.definition
        mock_examples.return_value = expected_group.examples
        mock_categ.return_value = expected_group.categories
        mock_subject.return_value = expected_group.subjects
        mock_parent.return_value = expected_group.parents
        mock_style.return_value = expected_group.styles
        mock_object.return_value = expected_group.objects
        mock_notes.return_value = expected_group.notes
        mock_usefulness.return_value = expected_group.usefulness

        group = DefGroup.read()

        self.assertEqual(group, expected_group)


if __name__ == '__main__':
    unittest.main()
