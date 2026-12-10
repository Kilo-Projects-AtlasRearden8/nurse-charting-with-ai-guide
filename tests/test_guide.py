"""Offline tests for the Charting Shift Notes with AI beginner manual.

These tests require no network, no API keys, and no secrets. They verify that the
manual's docs, static HTML site, README, and LICENSE are complete and consistent.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
SITE = ROOT / "site"

DOC_FILES = sorted(DOCS.glob("*.md"))
HTML_FILES = sorted(SITE.glob("*.html"))

MARKDOWN_LINK = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
HTML_LINK = re.compile(r'href=["\']([^"\']+)["\']')

PLACEHOLDER_TOKENS = ("todo", "fixme", "lorem ipsum", "tbd", "xxx", "[placeholder]", "insert text here")
SECRET_PATTERNS = (r"sk-[A-Za-z0-9]{8,}", r"api[_-]key", r"secret[_-]key", r"access[_-]token", r"password\s*=")


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class TestProjectStructure:
    def test_root_exists(self):
        assert ROOT.is_dir()

    def test_idea_exists(self):
        assert (ROOT / "idea.md").is_file()

    def test_readme_exists(self):
        assert (ROOT / "README.md").is_file()

    def test_license_exists(self):
        assert (ROOT / "LICENSE").is_file()

    def test_docs_folder_exists(self):
        assert DOCS.is_dir()

    def test_site_folder_exists(self):
        assert SITE.is_dir()


class TestDocs:
    def test_at_least_three_docs(self):
        assert len(DOC_FILES) >= 3

    def test_no_empty_docs(self):
        for doc in DOC_FILES:
            assert doc.read_text(encoding="utf-8").strip(), f"{doc} is empty"

    def test_total_word_count_at_least_3000(self):
        total = sum(len(_read(doc).split()) for doc in DOC_FILES)
        assert total >= 3000, f"total doc word count {total} is below 3000"

    def test_no_placeholder_content(self):
        for doc in DOC_FILES:
            text = _read(doc).lower()
            for token in PLACEHOLDER_TOKENS:
                assert token not in text, f"{doc} contains placeholder token {token!r}"

    def test_local_links_resolve(self):
        for doc in DOC_FILES:
            for target in MARKDOWN_LINK.findall(_read(doc)):
                if target.startswith(("http://", "https://", "mailto:")):
                    continue
                target_path = (doc.parent / target).resolve()
                assert target_path.is_file(), f"{doc} links to missing {target}"

    def test_covers_de_identification(self):
        text = " ".join(_read(doc).lower() for doc in DOC_FILES)
        assert "de-identif" in text

    def test_covers_shift_summary_drafting(self):
        text = " ".join(_read(doc).lower() for doc in DOC_FILES)
        assert "shift summary" in text

    def test_covers_printable_template(self):
        text = " ".join(_read(doc).lower() for doc in DOC_FILES)
        assert "template" in text

    def test_education_only_not_medical_advice(self):
        text = " ".join(_read(doc).lower() for doc in DOC_FILES)
        assert "education only" in text
        assert "medical advice" in text

    def test_no_patient_names_rule(self):
        text = " ".join(_read(doc).lower() for doc in DOC_FILES)
        assert "patient name" in text or "patient&rsquo;s name" in text


class TestSite:
    def test_index_exists(self):
        assert (SITE / "index.html").is_file()

    def test_at_least_four_html_pages(self):
        assert len(HTML_FILES) >= 4

    def test_no_placeholder_content(self):
        for page in HTML_FILES:
            text = _read(page).lower()
            for token in PLACEHOLDER_TOKENS:
                assert token not in text, f"{page} contains placeholder token {token!r}"

    def test_internal_links_resolve(self):
        for page in HTML_FILES:
            for target in HTML_LINK.findall(_read(page)):
                if target.startswith(("http://", "https://", "mailto:")):
                    continue
                target_path = (page.parent / target).resolve()
                assert target_path.is_file(), f"{page} links to missing {target}"

    def test_css_exists(self):
        assert (SITE / "style.css").is_file()


class TestReadme:
    def test_has_usage_section(self):
        text = _read(ROOT / "README.md")
        assert re.search(r"(?m)^#+\s*usage\s*$", text, re.IGNORECASE), "README missing Usage section"

    def test_usage_has_copy_paste_commands(self):
        text = _read(ROOT / "README.md")
        assert "```" in text or "pytest" in text

    def test_credits_adasdle_dynamics(self):
        text = _read(ROOT / "README.md")
        assert "Asdale Dynamics" in text


class TestLicense:
    def test_exact_copyright_line(self):
        text = _read(ROOT / "LICENSE")
        assert "Copyright (c) 2026 Asdale Dynamics, LLC" in text

    def test_is_mit_license(self):
        text = _read(ROOT / "LICENSE")
        assert "MIT License" in text

    def test_no_secrets(self):
        text = _read(ROOT / "LICENSE").lower()
        for pattern in SECRET_PATTERNS:
            assert not re.search(pattern, text), f"LICENSE contains secret pattern {pattern!r}"


class TestNoSecretsAcrossProject:
    def test_no_api_key_like_strings(self):
        for path in ROOT.rglob("*"):
            if path.is_dir() or ".git" in path.parts:
                continue
            if ".pytest_cache" in path.parts or "__pycache__" in path.parts:
                continue
            if path.suffix in {".pyc", ".png", ".jpg", ".pdf", ".zip"} or path.name == "test_guide.py":
                continue
            text = _read(path).lower()
            for pattern in SECRET_PATTERNS:
                assert not re.search(pattern, text), f"{path} contains secret pattern {pattern!r}"
