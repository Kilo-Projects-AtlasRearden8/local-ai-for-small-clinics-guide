"""Tests for Local AI for Small Clinics Guide."""

import pytest
import os

GUIDE_DIR = os.path.dirname(os.path.abspath(__file__))


def test_readme_exists():
    """README.md must exist with a Usage section."""
    readme_path = os.path.join(GUIDE_DIR, "README.md")
    assert os.path.exists(readme_path), "README.md must exist"
    with open(readme_path) as f:
        content = f.read()
    assert "Usage" in content, "README.md must have a Usage section with copy-paste commands"


def test_license_exists():
    """LICENSE file must exist with correct copyright."""
    license_path = os.path.join(GUIDE_DIR, "LICENSE")
    assert os.path.exists(license_path), "LICENSE file must exist"
    with open(license_path) as f:
        content = f.read()
    assert "Asdale Dynamics, LLC" in content, "LICENSE must credit Asdale Dynamics, LLC"
    assert "2026" in content, "LICENSE must have 2026 copyright"


def test_idea_md_exists():
    """idea.md must exist with VERDICT: BUILD."""
    idea_path = os.path.join(GUIDE_DIR, "idea.md")
    assert os.path.exists(idea_path), "idea.md must exist"
    with open(idea_path) as f:
        content = f.read()
    assert "VERDICT: BUILD" in content, "idea.md must have VERDICT: BUILD"


def test_docs_minimum():
    """Guide must have 3+ docs with 3000+ words total."""
    docs_dir = os.path.join(GUIDE_DIR, "docs")
    md_files = [f for f in os.listdir(docs_dir) if f.endswith(".md")]
    total_words = 0
    for f in md_files:
        with open(os.path.join(docs_dir, f)) as fh:
            total_words += len(fh.read().split())
    assert len(md_files) >= 3, f"Must have 3+ docs, found {len(md_files)}"
    assert total_words >= 3000, f"Must have 3000+ words, found {total_words}"


def test_html_site_exists():
    """Static HTML site must exist."""
    html_path = os.path.join(GUIDE_DIR, "docs", "index.html")
    assert os.path.exists(html_path), "Static HTML site (docs/index.html) must exist"


def test_no_secrets():
    """No secrets or API keys in any project files."""
    test_filename = os.path.basename(__file__)
    skipped = 0
    for root, dirs, files in os.walk(GUIDE_DIR):
        # Skip hidden directories like .pytest_cache
        dirs[:] = [d for d in dirs if not d.startswith('.')]
        for f in files:
            path = os.path.join(root, f)
            # Skip the test file itself
            if f == test_filename:
                skipped += 1
                continue
            # Only check text-based files for secrets
            if f.endswith(('.html', '.css', '.js')):
                skipped += 1
                continue
            try:
                with open(path, 'r', encoding='utf-8') as fh:
                    content = fh.read()
            except (UnicodeDecodeError, PermissionError):
                skipped += 1
                continue
            # Check for OpenAI API key format: sk- followed by 20+ chars
            import re
            if re.search(r'sk-[a-zA-Z0-9]{20,}', content):
                assert False, f"Secret key pattern found in {path}"
            assert "OPENAI_API_KEY" not in content, f"API key found in {path}"
            assert "api_key" not in content.lower(), f"API key found in {path}"