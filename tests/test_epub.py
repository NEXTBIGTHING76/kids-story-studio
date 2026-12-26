"""Tests for EPUB manuscript validation and archive structure."""

import copy
import json
import tempfile
import unittest
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

from tools.build_epub import ManuscriptError, ROOT, build_epub, validate_manuscript


class EpubBuilderTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manuscript_path = ROOT / "books" / "moonlit-meadow" / "book.json"
        cls.manuscript = json.loads(cls.manuscript_path.read_text(encoding="utf-8"))

    def test_sample_manuscript_validates(self):
        book = validate_manuscript(self.manuscript)
        self.assertEqual(len(book["chapters"]), 5)
        self.assertEqual(book["language"], "en")

    def test_duplicate_chapter_ids_are_rejected(self):
        manuscript = copy.deepcopy(self.manuscript)
        manuscript["chapters"][1]["id"] = manuscript["chapters"][0]["id"]
        with self.assertRaisesRegex(ManuscriptError, "duplicate chapter id"):
            validate_manuscript(manuscript)

    def test_empty_paragraphs_are_rejected(self):
        manuscript = copy.deepcopy(self.manuscript)
        manuscript["chapters"][0]["paragraphs"][0] = "  "
        with self.assertRaisesRegex(ManuscriptError, "non-empty string"):
            validate_manuscript(manuscript)

    def test_builds_valid_epub_container_and_chapter_content(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "sample.epub"
            build_epub(self.manuscript_path, output)
            with zipfile.ZipFile(output) as archive:
                self.assertEqual(archive.namelist()[0], "mimetype")
                self.assertEqual(archive.read("mimetype"), b"application/epub+zip")
                self.assertEqual(archive.getinfo("mimetype").compress_type, zipfile.ZIP_STORED)
                names = set(archive.namelist())
                self.assertIn("OEBPS/nav.xhtml", names)
                self.assertIn("OEBPS/content.opf", names)
                self.assertIn("OEBPS/the-evening-glimmer.xhtml", names)
                opf = ET.fromstring(archive.read("OEBPS/content.opf"))
                self.assertEqual(opf.attrib["version"], "3.0")
                chapter = archive.read("OEBPS/the-evening-glimmer.xhtml").decode("utf-8")
                self.assertIn("The meadow was growing quiet.", chapter)
                self.assertIn("xml:lang=\"en\"", chapter)


if __name__ == "__main__":
    unittest.main()
