"""Check rendered links and media against the GitHub Pages project path."""

from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

PROJECT_URL = "https://1stankin.github.io/smartWH-docs/"


class PageLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls = []
        self.anchors = set()

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if attributes.get("id"):
            self.anchors.add(attributes["id"])
        for attr in ("href", "src", "poster"):
            if attributes.get(attr):
                self.urls.append(attributes[attr])


def check_site(site: Path) -> None:
    pages = {}
    for page in site.rglob("*.html"):
        links = PageLinks()
        links.feed(page.read_text(encoding="utf-8"))
        pages[page] = links

    project = urlsplit(PROJECT_URL)
    missing = []
    for page, links in pages.items():
        page_url = urljoin(PROJECT_URL, page.relative_to(site).as_posix())
        for url in links.urls:
            target = urlsplit(urljoin(page_url, url))
            if target.netloc != project.netloc or target.scheme not in ("http", "https"):
                continue
            path = unquote(target.path)
            if path.startswith(project.path):
                local = site / path.removeprefix(project.path)
                if local.is_dir():
                    local = local / "index.html"
                if local.is_file():
                    if local not in pages or not target.fragment:
                        continue
                    if unquote(target.fragment) in pages[local].anchors:
                        continue
            missing.append(f"{page.relative_to(site)} -> {url}")
    if missing:
        raise SystemExit("Broken site links:\n" + "\n".join(sorted(set(missing))))
    print(f"Checked links, fragments and media in {len(pages)} HTML pages.")
