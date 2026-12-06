"""Check the public profile and its repository-relative artwork."""
from html.parser import HTMLParser
from pathlib import Path
import re
import xml.etree.ElementTree as ET

root = Path(__file__).resolve().parents[1]
profile = root / "profile" / "README.md"
body = profile.read_text()


class Artwork(HTMLParser):
    def handle_starttag(self, tag, attrs):
        if tag == "img":
            values = dict(attrs)
            assert values["alt"].strip()
            path = (profile.parent / values["src"]).resolve()
            path.relative_to(profile.parent)
            assert ET.parse(path).getroot().tag.endswith("}svg")


assert body.startswith("<img") and "# Lightning Dust Mite" in body
Artwork().feed(body)
assert re.findall(r"\]\((https?://[^ )]+)\)", body) == [
    "https://github.com/Lightning-Dust-Mite/codebax-in-browser"
]
print("Profile heading, artwork, alt text and public product link verified.")
