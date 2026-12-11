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


assert body.startswith("<img") and "# LIGHTNING DUST MITE" in body
for phrase in (
    "Infinitely Curious. Relentlessly Efficient.",
    "An independent software engineering studio.",
    "Your browser is not an IDE. But reading code should feel like one.",
):
    assert phrase in body
Artwork().feed(body)
assert re.findall(r"\]\((https?://[^ )]+)\)", body) == [
    "https://github.com/Lightning-Dust-Mite/codebax-in-browser",
    "https://github.com/Chisanan232#agentic-work-philosophy-awp",
]
print("Profile heading, artwork, alt text and public product link verified.")
