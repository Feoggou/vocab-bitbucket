import unittest
from unittest.mock import patch

from vocabulary.entries.definition import *


class DefinitionTest(unittest.TestCase):
    @patch.object(UsefulnessReader, "read")
    @patch.object(ItemReader, "read")
    @patch.object(StyleReader, "read")
    @patch.object(ObjectReader, "read")
    @patch.object(ParentReader, "read")
    @patch.object(SubjectReader, "read")
    @patch.object(DomainReader, "read")
    @patch.object(ListReader, "read")
    @patch.object(NotEmptyItemReader, "read")
    @patch.object(GramValueReader, "read")
    def test_definition(self, mock_gram, mock_sense, mock_examples, mock_domain,
                        mock_subject, mock_parent, mock_object, mock_style, mock_notes, mock_usefulness):

        expected_group = Definition(gram_value="verb", sense="my sense", notes="my notes", usefulness=3,
                                    examples=["ex1", "ex2"], domains=["c1", "c2"], subjects=["subj1", "subj2"],
                                    objects=["obj1", "obj2"], parents=["p1"], styles=["s1", "s2", "s3"])

        mock_gram.return_value = expected_group.gram_value
        mock_sense.return_value = expected_group.sense
        mock_examples.return_value = expected_group.examples
        mock_domain.return_value = expected_group.domains
        mock_subject.return_value = expected_group.subjects
        mock_parent.return_value = expected_group.parents
        mock_style.return_value = expected_group.styles
        mock_object.return_value = expected_group.objects
        mock_notes.return_value = expected_group.notes
        mock_usefulness.return_value = expected_group.usefulness

        group = Definition.read()

        self.assertEqual(group, expected_group)


if __name__ == '__main__':
    unittest.main()
