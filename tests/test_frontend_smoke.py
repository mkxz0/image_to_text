from html.parser import HTMLParser
from pathlib import Path
import unittest


class DocumentParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.scripts = 0

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if "id" in values:
            self.ids.add(values["id"])
        if tag == "script":
            self.scripts += 1


class FrontendSmokeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = Path("index.html").read_text(encoding="utf-8")
        cls.parser = DocumentParser()
        cls.parser.feed(cls.html)

    def test_document_parses_and_has_workspace_sections(self):
        self.assertIn("DataClean", self.html)
        self.assertIn("نَقِّ", self.html)
        for element_id in ("file", "drop", "table", "undo", "redo", "exportCsv"):
            self.assertIn(element_id, self.parser.ids)

    def test_supported_formats_are_declared(self):
        for extension in (".csv", ".xlsx", ".xls", ".json", ".txt"):
            self.assertIn(extension, self.html)

    def test_core_operations_are_present(self):
        for operation in ("dedupe", "trim", "empty", "lower", "upper", "sort", "filter"):
            self.assertIn(operation, self.html)

    def test_no_legacy_product_branding_in_page(self):
        self.assertNotIn("Decision Intelligence Operating System", self.html)
        self.assertNotIn("DIOS", self.html)


if __name__ == "__main__":
    unittest.main()
