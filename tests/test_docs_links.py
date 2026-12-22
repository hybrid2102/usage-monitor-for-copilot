"""
Documentation Link Tests
========================

Tests for the links between the Markdown documents. GitHub resolves a heading
anchor silently: a renamed heading leaves the link in place and scrolls
nowhere, without any visible failure.
"""
from __future__ import annotations

import re
import unittest
from pathlib import Path

REPOSITORY = Path(__file__).resolve().parent.parent
DOCUMENTS = [REPOSITORY / 'README.md', *sorted((REPOSITORY / 'docs').glob('*.md'))]


def _anchors(document: Path) -> set[str]:
    """Return the anchor GitHub generates for every heading in a document, skipping fenced code blocks."""
    anchors = set()
    inside_fence = False

    for line in document.read_text(encoding='utf-8').split('\n'):
        if line.startswith('```'):
            inside_fence = not inside_fence
            continue

        if inside_fence:
            continue

        heading = re.match(r'^#{1,6}\s+(.*)$', line)
        if heading:
            anchors.add(re.sub(r'[^a-z0-9 _-]', '', heading.group(1).lower()).replace(' ', '-'))

    return anchors


class TestDocumentLinks(unittest.TestCase):
    def test_relative_links_and_anchors_resolve(self):
        for document in DOCUMENTS:
            for target, anchor in re.findall(r'\]\((?!https?:)([^)#]*)(?:#([^)]*))?\)', document.read_text(encoding='utf-8')):
                with self.subTest(document=document.name, target=target, anchor=anchor):
                    linked = (document.parent / target).resolve() if target else document
                    self.assertTrue(linked.exists(), f'{document.name} links to {target}, which does not exist')
                    if anchor:
                        self.assertIn(anchor, _anchors(linked), f'{document.name} links to #{anchor}, which no heading produces')


if __name__ == '__main__':
    unittest.main()
