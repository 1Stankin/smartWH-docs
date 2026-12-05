"""Build both editions for a project site, regardless of its URL prefix."""

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from check_links import check_site

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
BUILD = ROOT / "_build"
SITE = BUILD / "html"
LANGUAGES = ("ru", "en")


def pages(language):
    source = DOCS / language
    return {path.relative_to(source) for path in source.rglob("*.md")}


def main():
    differences = pages("ru") ^ pages("en")
    if differences:
        for path in sorted(differences):
            print(f"Missing translation: {path}", file=sys.stderr)
        return 1

    BUILD.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="site-", dir=BUILD) as staging:
        workspace = Path(staging)
        output = workspace / "html"
        for language in LANGUAGES:
            subprocess.run(
                [
                    sys.executable, "-m", "sphinx", "-b", "dirhtml", "-E", "-n", "-W",
                    "-c", str(DOCS), "-D", f"language={language}",
                    "-d", str(workspace / "doctrees" / language),
                    str(DOCS / language), str(output / language),
                ],
                check=True,
            )
        shutil.copyfile(DOCS / "_templates" / "redirect.html", output / "index.html")
        check_site(output)

        # Keep the last working preview available if either edition fails to build.
        previous = workspace / "previous"
        if SITE.exists():
            SITE.rename(previous)
        try:
            output.rename(SITE)
        except OSError:
            if previous.exists():
                previous.rename(SITE)
            raise
    return 0


if __name__ == "__main__":
    sys.exit(main())
