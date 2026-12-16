from html.parser import HTMLParser
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
HTML = ROOT / "index.html"

class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.scripts = 0
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if tag == "script":
            self.scripts += 1

class SiteTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = HTML.read_text(encoding="utf-8")
        cls.parser = PageParser()
        cls.parser.feed(cls.source)

    def test_file_exists_and_is_utf8_html(self):
        self.assertTrue(HTML.is_file())
        self.assertIn('<html lang="ru">', self.source)
        self.assertIn('charset="utf-8"', self.source)

    def test_required_interactions_exist(self):
        for element_id in ("domain", "host", "rtype", "value", "ttl", "add",
                           "sample", "clear", "lookup", "runlookup",
                           "copycmd", "download", "validation"):
            with self.subTest(element_id=element_id):
                self.assertIn(f'id="{element_id}"', self.source)

    def test_no_duplicate_ids(self):
        self.assertEqual(len(self.parser.ids), len(set(self.parser.ids)))

    def test_app_script_and_levels_exist(self):
        self.assertGreaterEqual(self.parser.scripts, 1)
        for marker in ("Уровень 1", "Уровень 2", "Уровень 3",
                       "Контрольные вопросы", "nslookup"):
            self.assertIn(marker, self.source)

    def test_dns_validation_logic_present(self):
        for marker in ("203.0.113.10", "CNAME конфликтует",
                       "TTL должен быть", "NXDOMAIN"):
            self.assertIn(marker, self.source)

if __name__ == "__main__":
    unittest.main()
