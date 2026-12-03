"""Smoke test ensuring monorepo skill structure is discoverable."""

from pathlib import Path


def test_repo_root_has_readme() -> None:
    """Verify README.md exists at repository root."""
    assert Path("README.md").exists()
