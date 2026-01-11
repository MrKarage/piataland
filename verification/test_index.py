import unittest
from html.parser import HTMLParser

class IndexParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.found_title = False
        self.title_content = ""
        self.in_title = False
        self.found_meta_desc = False
        self.found_accessible_bg_1 = False
        self.found_accessible_bg_2 = False

    def handle_starttag(self, tag, attrs):
        attr_dict = dict(attrs)
        if tag == "title":
            self.in_title = True
        elif tag == "meta" and attr_dict.get("name") == "description":
            if "Piataland - Family, Flavor, Fun" in attr_dict.get("content", ""):
                self.found_meta_desc = True
        elif tag == "div":
            role = attr_dict.get("role")
            aria_label = attr_dict.get("aria-label")
            if role == "img":
                if aria_label == "Happy family laughing together at a table in a bright cafe setting":
                    self.found_accessible_bg_1 = True
                elif aria_label == "Kids playing in a colorful, safe indoor playground with slides and ball pits":
                    self.found_accessible_bg_2 = True

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False

    def handle_data(self, data):
        if self.in_title:
            self.title_content += data

class TestIndexHTML(unittest.TestCase):
    def test_index_content(self):
        with open("index.html", "r", encoding="utf-8") as f:
            content = f.read()

        parser = IndexParser()
        parser.feed(content)

        self.assertIn("Piataland - Family, Flavor, Fun", parser.title_content, "Title should contain 'Piataland - Family, Flavor, Fun'")
        self.assertTrue(parser.found_meta_desc, "Meta description should be present and correct")
        self.assertTrue(parser.found_accessible_bg_1, "First background image should be accessible")
        self.assertTrue(parser.found_accessible_bg_2, "Second background image should be accessible")

if __name__ == "__main__":
    unittest.main()
