"""Offline tests for src/post_text.py. No network calls."""

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.post_text import clean_post_text, clean_title  # noqa: E402

EM, EN = "—", "–"


class TitleTests(unittest.TestCase):
    def test_dashes_become_comma(self):
        self.assertEqual(clean_title("Space Foundations " + EM + " Real-Time Systems"),
                         "Space Foundations, Real-Time Systems")
        self.assertEqual(clean_title("Engineer " + EN + " Search"), "Engineer, Search")
        self.assertEqual(clean_title("Engineer" + EM + "Search"), "Engineer, Search")

    def test_hyphens_and_plain_titles_unchanged(self):
        for t in ["Sr. Staff Software Engineer - Delivery Retrieval Infrastructure",
                  "Senior Software Engineer, Native Mobile", "Real-Time Systems"]:
            self.assertEqual(clean_title(t), t)

    def test_edges(self):
        self.assertEqual(clean_title("Engineer " + EM), "Engineer")
        self.assertEqual(clean_title(None), "")


class PostTextTests(unittest.TestCase):
    def test_headers_become_plain(self):
        self.assertEqual(clean_post_text("**Coinbase**\n\nCoinbase: Engineer - Remote"),
                         "Coinbase\n\nCoinbase: Engineer - Remote")
        self.assertEqual(clean_post_text("__Data Science__"), "Data Science")
        self.assertEqual(clean_post_text("## Data Science\n`Stripe`"), "Data Science\nStripe")

    def test_dashes_outside_titles_are_left_alone(self):
        text = "Hiring across teams" + EM + "apply\nA " + EN + " B"
        self.assertEqual(clean_post_text(text), text)

    def test_links_untouched(self):
        url = "https://example.com/jobs/a__b**c`d?x=1#frag"
        text = "**Acme**\nAcme: Engineer - NYC\n" + url + "\n"
        self.assertEqual(clean_post_text(text), "Acme\nAcme: Engineer - NYC\n" + url + "\n")

    def test_hashtags_kept(self):
        tags = "#SoftwareEngineering #ProductManagement #TechJobs #Hiring"
        self.assertEqual(clean_post_text("# Title\n\n" + tags), "Title\n\n" + tags)

    def test_clean_text_is_unchanged(self):
        text = ("Open roles this week.\n\nCoinbase\n\nCoinbase: Engineer - Remote - USA\n"
                "https://example.com/1\n\nRoles come from each company's public careers page.\n\n"
                "Follow this page to get timely updates, and start your journey at "
                "https://careermirror.ai\n\n#TechJobs #Hiring")
        self.assertEqual(clean_post_text(text), text)


if __name__ == "__main__":
    unittest.main()
