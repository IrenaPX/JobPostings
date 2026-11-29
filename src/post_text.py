"""
post_text.py
Plain-text cleanup for the LinkedIn drafts the bots email.

The email text is pasted into LinkedIn as is, and LinkedIn does not render
Markdown, so a header written as **Coinbase** would show its asterisks.
This module removes those markers from the post, and swaps em-dashes and
en-dashes in job titles for a comma. Used by both tech_main.py and main.py.

Links are never altered: anything that starts with http:// or https:// is
passed through untouched. Hashtags are kept too.
"""

import re

_URL = re.compile(r"(https?://\S+)")
# Em-dash and en-dash, with any spaces or tabs around them.
_DASH = re.compile(r"[ \t]*[—–][ \t]*")
# A Markdown heading is "# Title": hashes, then a space. A hashtag such as
# "#Hiring" has no space after the hash, so it is left alone.
_HEADING = re.compile(r"^[ \t]{0,3}#{1,6}[ \t]+", re.MULTILINE)
# Bold and its variants: two or more asterisks or underscores in a row.
_BOLD = re.compile(r"\*{2,}|_{2,}")


def clean_title(title):
    """'Space Foundations — Real-Time Systems' -> 'Space Foundations, Real-Time Systems'."""
    return _DASH.sub(", ", title or "").strip(" ,")


def _clean_segment(text):
    return _BOLD.sub("", text).replace("`", "")


def clean_post_text(text):
    """
    Returns the post as plain text: no **, __, # headings or backticks.
    Wording, order, links and hashtags stay as they are. Dashes are not
    touched here; job titles are cleaned with clean_title before drafting.
    """
    text = _HEADING.sub("", text or "")
    pieces = _URL.split(text)
    # re.split with one group puts the links at the odd positions.
    return "".join(p if i % 2 else _clean_segment(p) for i, p in enumerate(pieces))
