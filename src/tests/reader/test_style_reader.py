import unittest
from unittest.mock import patch

from vocabulary.reader.line_list import LineListReader
from vocabulary.reader.style import StyleReader

from vocabulary.tag.style_catalog import StyleCatalog


class StyleReaderTest(unittest.TestCase):
    def test_readStyles(self):
        reader = StyleReader(msg="dummy")
        catalog_styles = ["s1", "s2", "s3", "s4"]
        read_styles = ["s1", "s3"]

        with patch.object(StyleCatalog, "read") as mock_catalog_read:
            mock_catalog_read.return_value = catalog_styles
            with patch.object(StyleReader, "output_existing") as mock_output:
                with patch.object(LineListReader, "read") as mock_line_read:
                    mock_line_read.return_value = read_styles
                    with patch.object(StyleCatalog, "update_with") as mock_catalog_update:

                        result = reader.read()

        mock_line_read.assert_called_once()
        mock_output.assert_called_once_with(catalog_styles)
        self.assertListEqual(result, read_styles)
        mock_catalog_update.assert_called_once_with(read_styles)


if __name__ == '__main__':
    unittest.main()
