"""Check local Markdown links and heading fragments without network access."""
from pathlib import Path
import re
import unittest
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]


def prose(text):
    """Ignore fenced examples, including Markdown and Mermaid snippets."""
    fence = ""
    for number, line in enumerate(text.splitlines(), 1):
        if fence:
            if re.fullmatch(r" {0,3}" + fence + fence[0] + r"*\s*", line):
                fence = ""
        elif match := re.match(r" {0,3}(`{3,}|~{3,})", line):
            fence = match[1]
        else:
            yield number, line


def anchors(lines):
    result = set()
    for _, line in lines:
        if match := re.match(r" {0,3}#{1,6}\s+(.+)", line):
            title = re.sub(r"\[([^]]+)\]\([^)]+\)", r"\1", match[1])
            base = re.sub(r"[^\w -]", "", title.strip().lower()).replace(" ", "-")
            slug = base
            index = 0
            while slug in result:
                index += 1
                slug = f"{base}-{index}"
            result.add(slug)
    return result


def local_links(lines):
    for number, line in lines:
        line = re.sub(r"`[^`]*`", "", line)
        for match in re.finditer(r"(?:\]\(|^ {0,3}\[[^]]+\]:)\s*(<[^>]+>|[^\s)]+)", line):
            url = match[1].strip("<>")
            parts = urlsplit(url)
            if not parts.scheme and not parts.netloc:
                yield number, url, unquote(parts.path), unquote(parts.fragment)


class WorkflowLinksTest(unittest.TestCase):
    def test_local_markdown_links(self):
        pages = sorted([*ROOT.glob("*.md"), *(ROOT / "docs").rglob("*.md")])
        docs = {page: list(prose(page.read_text(encoding="utf-8"))) for page in pages}
        fragments = {page: anchors(lines) for page, lines in docs.items()}
        for page, lines in docs.items():
            for number, url, path, fragment in local_links(lines):
                with self.subTest(source=f"{page.relative_to(ROOT)}:{number}", link=url):
                    base = ROOT if path.startswith("/") else page.parent
                    dest = (base / path.lstrip("/")).resolve() if path else page
                    self.assertTrue(dest.is_relative_to(ROOT) and dest.exists(), "missing local target")
                    if fragment:
                        if dest.is_dir():
                            dest = dest / "README.md"
                        self.assertIn(fragment, fragments.get(dest, set()), "missing heading")

    def test_example_report_paths(self):
        """Older reports reference docs from the repo root or from examples/."""
        for file in sorted((ROOT / "examples").glob("*.json")):
            data = file.read_text(encoding="utf-8")
            for ref in re.findall(r'"((?:\.\./)?docs/[^"]+\.md)"', data):
                with self.subTest(example=file.name, document=ref):
                    base = file.parent if ref.startswith("../") else ROOT
                    path = (base / ref).resolve()
                    self.assertTrue(path.is_relative_to(ROOT / "docs") and path.is_file())

    def test_fenced_examples_and_repeated_headings(self):
        lines = list(prose("## 原机换 IP\n````md\n```\n[skip](missing.md)\n````\n"
                           "~~~\n# ignored\n~~~\n## 原机换 IP\n[again](#原机换-ip-1)"))
        self.assertEqual(anchors(lines), {"原机换-ip", "原机换-ip-1"})
        self.assertEqual(list(local_links(lines)), [(10, "#原机换-ip-1", "", "原机换-ip-1")])
