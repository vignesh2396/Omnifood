"""Static-site sanity check: parse every HTML file and verify that all
local src/href references point to existing files."""

import os
import re
import sys
from html.parser import HTMLParser

EXTERNAL = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.-]*:")


class AssetCollector(HTMLParser):
    """Collects src/href attribute values from every start tag."""

    def __init__(self):
        super().__init__()
        self.refs = set()

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if name in ("src", "href") and value:
                self.refs.add(value.strip())


def is_external(ref):
    if ref.startswith("//") or ref.startswith("#") or ref.startswith("mailto:"):
        return True
    if EXTERNAL.match(ref):
        return True
    return False


def local_target(ref, base_dir):
    """Resolve a local ref against the HTML file's directory.

    Root-absolute refs ("/x/y") are resolved from the repository root.
    """
    path = ref.split("#", 1)[0].split("?", 1)[0]
    if path.startswith("/"):
        return os.path.normpath(path.lstrip("/"))
    return os.path.normpath(os.path.join(base_dir, path))


def check_html(path):
    """Return a list of problems for the given HTML file."""
    problems = []
    base_dir = os.path.dirname(path)
    with open(path, encoding="utf-8") as handle:
        source = handle.read()
    parser = AssetCollector()
    try:
        parser.feed(source)
    except Exception as exc:
        return [f"{path}: HTML parse error: {exc}"]
    for ref in sorted(parser.refs):
        if is_external(ref):
            continue
        target = local_target(ref, base_dir)
        if not os.path.isfile(target):
            problems.append(f"{path}: missing asset {ref}")
    return problems


def main():
    errors = []
    for root, dirs, files in os.walk("."):
        dirs[:] = [d for d in dirs if d != ".git"]
        for name in files:
            if not name.endswith(".html"):
                continue
            path = os.path.join(root, name)
            errors.extend(check_html(path))
    if errors:
        for error in errors:
            print(error)
        sys.exit(1)
    print("HTML files parse and all local assets resolve")


if __name__ == "__main__":
    main()
